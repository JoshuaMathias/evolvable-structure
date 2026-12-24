"""The steps of a flow function, read from its code without running it, in the form ``flow.json`` gives them, so that the outline, the budget listing and the diagram serve both.

A step is a call of a solution, a question, a loop, or a condition that decides whether one of these happens. A helper function of the flow's own package is read too, in place. What can't be
read from the code, a call through a name decided while running, is absent here and is shown from the record, marked as observed."""
from __future__ import annotations

import ast
import builtins
import importlib
import inspect
import textwrap
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.runtime.implementation_selection.declare import Solution

Step = Dict[str, Any]
ENDS = {ast.Return: "return", ast.Raise: "raise", ast.Break: "break", ast.Continue: "continue"}


class Reader:
    def __init__(self, function: Callable[..., Any]):
        from esoi.runtime.run_a_solution_flow import flow_function
        self.own = {flow_function.ask_person: "ask_person", flow_function.ask_model: "ask_model", flow_function.call: "call", flow_function.at_most: "at_most", flow_function.keep: "keep"}
        self.used: Dict[str, int] = {}
        self.lines: Dict[Tuple[str, int, str], str] = {}     # (file, line, what is called) -> the step's id
        self.around: Dict[str, Tuple[str, ...]] = {}         # step -> the loops around it
        self.rules: Dict[str, str] = {}                      # loop -> the rule that ends it
        self.problems: List[str] = []
        self.loops: List[str] = []
        self.open: List[Any] = []
        self.steps = self.function(function)

    def function(self, function: Any) -> List[Step]:
        """The steps of one function; the flow itself, or a helper read in place."""
        function = inspect.unwrap(function)
        try:
            lines, first = inspect.getsourcelines(function)
        except (OSError, TypeError):
            return []
        tree = ast.parse(textwrap.dedent("".join(lines))).body[0]
        ast.increment_lineno(tree, first - 1)
        self.open.append((function, dict(self.imported(tree, function))))
        try:
            steps = self.body(tree.body)
            return steps[:-1] if steps and steps[-1].get("ends") == "return" else steps    # the return it ends with leads nowhere else
        finally:
            self.open.pop()

    @staticmethod
    def imported(tree: ast.AST, function: Any) -> List[Tuple[str, Any]]:
        """Names a function imports in its own body."""
        out: List[Tuple[str, Any]] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                try:
                    module = importlib.import_module("." * node.level + (node.module or ""), function.__globals__.get("__package__"))
                except ImportError:
                    continue
                out += [(a.asname or a.name, getattr(module, a.name, None)) for a in node.names]
        return out

    def target(self, node: ast.AST) -> Any:
        """What a name in the code stands for, or None when that is decided while running."""
        function, imported = self.open[-1]
        if isinstance(node, ast.Name):
            closed = dict(zip(function.__code__.co_freevars, (c.cell_contents for c in function.__closure__ or ())))
            for names in (imported, closed, function.__globals__, vars(builtins)):
                if node.id in names:
                    return names[node.id]
            return None
        if isinstance(node, ast.Attribute):
            holder = self.target(node.value)
            return getattr(holder, node.attr, None) if inspect.ismodule(holder) else None
        return None

    def name(self, wanted: str, node: ast.AST, called: str) -> str:
        """A step's id, unique in the flow, and the lines that lead to it while the flow runs."""
        times = self.used[wanted] = self.used.get(wanted, 0) + 1
        sid = wanted if times == 1 else f"{wanted}-{times}"
        for line in range(node.lineno, (node.end_lineno or node.lineno) + 1):
            self.lines.setdefault((self.open[-1][0].__code__.co_filename, line, called), sid)
        self.around[sid] = tuple(self.loops)
        return sid

    # statements

    def body(self, statements: List[ast.stmt]) -> List[Step]:
        return [step for statement in statements for step in self.statement(statement)]

    def statement(self, node: ast.stmt) -> List[Step]:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            return []
        if isinstance(node, ast.If):
            before, then, other = self.value(node.test), self.body(node.body), self.body(node.orelse)
            return before + self.condition(node.test, then, other)
        if type(node) in ENDS:
            return [s for child in ast.iter_child_nodes(node) for s in self.value(child)] + [{"id": ENDS[type(node)], "ends": ENDS[type(node)]}]
        if isinstance(node, (ast.For, ast.AsyncFor)):
            return self.loop(node)
        if isinstance(node, ast.While):
            inner = self.value(node.test) + self.body(node.body)
            if inner:
                self.problems.append(f"line {node.lineno}: a `while` loop that calls solutions has no limit; write `for attempt in at_most(N):` and `break` when it is done")
            return inner + self.body(node.orelse)
        if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            return self.value(node.value, " = ".join(ast.unparse(t) for t in targets))
        if isinstance(node, ast.Try):
            return self.body(node.body) + [s for h in node.handlers for s in self.condition(h.type, self.body(h.body), [], f"{ast.unparse(h.type) if h.type else 'an error'} is raised")] \
                + self.body(node.orelse) + self.body(node.finalbody)
        if isinstance(node, ast.Match):
            return self.value(node.subject) + [s for case in node.cases for s in self.condition(None, self.body(case.body), [], f"{ast.unparse(node.subject)} is {ast.unparse(case.pattern)}")]
        out: List[Step] = []
        for child in ast.iter_child_nodes(node):
            out += self.statement(child) if isinstance(child, ast.stmt) else self.value(child)
        return out

    def condition(self, test: Optional[ast.AST], then: List[Step], other: List[Step], text: str = "") -> List[Step]:
        if not then and not other:
            return []
        self.used["if"] = self.used.get("if", 0) + 1
        return [{"id": f"if-{self.used['if']}", "if": text or ast.unparse(test), "then": then, "else": other}]

    def loop(self, node: Any) -> List[Step]:
        limited = isinstance(node.iter, ast.Call) and self.own.get(self.hashable(self.target(node.iter.func))) == "at_most"
        before = [] if limited else self.value(node.iter)
        sid = self.name("again" if limited else f"each-{ast.unparse(node.target)}" if isinstance(node.target, ast.Name) else "each", node.iter, "at_most" if limited else "for")
        self.loops.append(sid)
        inner = self.body(node.body)
        self.loops.pop()
        after = self.body(node.orelse)
        if limited:
            rule = " or ".join(self.breaks(node.body)) or "break"
            self.rules[sid] = rule
            limit = ast.unparse(node.iter.args[0]) if node.iter.args else "?"
            return [{"id": sid, "repeat_until": rule, "max": int(limit) if limit.isdigit() else limit, "do": inner}] + after
        return before + ([{"id": sid, "for_each": ast.unparse(node.iter), "as": ast.unparse(node.target), "do": inner}] if inner else []) + after

    @staticmethod
    def breaks(statements: List[ast.stmt]) -> List[str]:
        """The conditions under which a loop's own body leaves it."""
        out: List[str] = []
        for node in statements:
            if isinstance(node, ast.If):
                if any(isinstance(n, (ast.Break, ast.Return)) for n in node.body):
                    out.append(ast.unparse(node.test))
                else:
                    out += Reader.breaks(node.body)
                out += Reader.breaks(node.orelse)
        return out

    # expressions, in the order Python evaluates them

    def value(self, node: Optional[ast.AST], bound: str = "") -> List[Step]:
        if node is None or isinstance(node, ast.Lambda):
            return []
        if isinstance(node, ast.Call):
            return self.called(node, bound)
        if isinstance(node, ast.IfExp):
            return self.value(node.test) + self.condition(node.test, self.value(node.body, bound), self.value(node.orelse, bound))
        if isinstance(node, ast.BoolOp):
            first, rest = self.value(node.values[0]), [s for v in node.values[1:] for s in self.value(v)]
            return first + self.condition(node.values[0], *((rest, []) if isinstance(node.op, ast.And) else ([], rest)))
        if isinstance(node, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
            before = self.value(node.generators[0].iter)
            sid = self.name("each", node, "for")
            self.loops.append(sid)
            inner = [s for g in node.generators for test in g.ifs for s in self.value(test)]
            for part in ([node.key, node.value] if isinstance(node, ast.DictComp) else [node.elt]):
                inner += self.value(part)
            self.loops.pop()
            return before + ([{"id": sid, "for_each": ast.unparse(node.generators[0].iter), "as": ast.unparse(node.generators[0].target), "do": inner}] if inner else [])
        return [s for child in ast.iter_child_nodes(node) for s in self.value(child)]

    @staticmethod
    def hashable(value: Any) -> Any:
        try:
            hash(value)
            return value
        except TypeError:
            return None

    def called(self, node: ast.Call, bound: str) -> List[Step]:
        before = [s for part in list(node.args) + [k.value for k in node.keywords] for s in self.value(part)]
        found = self.hashable(self.target(node.func))
        given = ", ".join([ast.unparse(a) for a in node.args] + [f"{k.arg}={ast.unparse(k.value)}" for k in node.keywords])
        shown = {"as": bound} if bound else {}
        if isinstance(found, Solution):
            return before + [{"id": self.name(found.solution_id, node, found.solution_id), "call": found.solution_id, "input": given or "nothing", **shown}]
        kind = self.own.get(found) if found is not None else None
        if kind == "call" and node.args:
            if not isinstance(node.args[0], ast.Constant):
                return before    # the id is decided while running: the record shows it
            sid = node.args[0].value
            return before + [{"id": self.name(sid, node, sid), "call": sid, "input": ", ".join(ast.unparse(a) for a in node.args[1:]) or "nothing", **shown}]
        if kind in ("ask_person", "ask_model") and node.args:
            text = node.args[0].value if isinstance(node.args[0], ast.Constant) else ast.unparse(node.args[0])
            name = bound if bound.isidentifier() else kind.replace("_", "-")
            return before + [{"id": self.name(name, node, kind), ("pause" if kind == "ask_person" else "ask_model"): text, **shown}]
        if kind == "keep" and node.args:
            varying = self.hashable(self.target(node.args[0]))
            name = getattr(varying, "__name__", "") or ast.unparse(node.args[0]).rpartition(".")[2]
            return before + [{"id": self.name(name.replace("_", "-"), node, name), "keep": given, **shown}]
        if inspect.isfunction(found) and found not in [one for one, _ in self.open] and found.__module__.split(".")[0] == self.open[0][0].__module__.split(".")[0]:
            sid = self.name(found.__name__.replace("_", "-"), node, found.__name__)
            self.loops.append(sid)    # like a loop, it is finished only when all of it is
            inner = self.function(found)
            self.loops.pop()
            return before + ([{"id": sid, "group": found.__name__, "do": inner}] if any("ends" not in s for s in inner) else [])
        return before + ([] if isinstance(node.func, ast.Name) else self.value(node.func))


def diagram(steps: List[Step], observed: Optional[List[str]] = None) -> str:
    """The flow as a Mermaid flowchart. ``observed`` are the calls only a recorded run shows."""
    lines, count = ["flowchart TD", "  accTitle: The steps of a flow, from start to end",
                    "  accDescr: Each box is a step and each arrow leads to the next one; yes and no mark a condition. The command esoi run-flow INTENT lists the same steps in words."], [0]

    def node(text: str, shape: str = "[]") -> str:
        count[0] += 1
        clean = str(text).replace('"', "'").replace("\n", " ")
        lines.append(f'  n{count[0]}{shape[:len(shape) // 2]}"{clean}"{shape[len(shape) // 2:]}')
        return f"n{count[0]}"

    def link(ends: List[Tuple[str, str]], to: str) -> None:
        lines.extend(f"  {one} -->{f'|{label}|' if label else ''} {to}" for one, label in ends)

    def draw(some: List[Step], ends: List[Tuple[str, str]]) -> List[Tuple[str, str]]:
        for s in some:
            if "ends" in s:
                target = around[-1] if s["ends"] in ("break", "continue") and around else returns[-1]
                (target["again"] if s["ends"] == "continue" and around else target["out"]).extend(ends)
                return []
            if "group" in s:
                returns.append({"out": []})
                ends = draw(s["do"], ends) + returns.pop()["out"]
            elif "if" in s:
                here = node(s["if"], "{}")
                link(ends, here)
                ends = draw(s.get("then") or [], [(here, "yes")]) + draw(s.get("else") or [], [(here, "no")])
            elif "for_each" in s or "repeat_until" in s:
                here = node(f"for each {s.get('as', 'item')} in {s['for_each']}" if "for_each" in s else f"repeat, at most {s.get('max')} times, then ask the owner", "{{}}")
                link(ends, here)
                around.append({"out": [], "again": []})
                inner = draw(s.get("do") or [], [(here, "each")])
                left = around.pop()
                link(inner + left["again"], here)
                ends = ([] if "repeat_until" in s and left["out"] else [(here, "done")]) + left["out"]
            else:
                here = node(s["call"] if "call" in s else s.get("pause") or s.get("ask_model") or s.get("keep") or s["id"], "[]" if "call" in s or "keep" in s else "([])")
                link(ends, here)
                ends = [(here, "")]
        return ends
    around: List[Dict[str, List[Tuple[str, str]]]] = []     # the loops being drawn: what leaves each one, and what starts its next round
    returns: List[Dict[str, List[Tuple[str, str]]]] = [{"out": []}]     # the functions being drawn: what returns early from each
    ends = draw(steps, [(node("start", "(())"), "")]) + returns[0]["out"]
    link(ends, node("end", "(())"))
    for name in observed or []:
        node(f"{name} (observed in a run)")
    return "\n".join(lines)
