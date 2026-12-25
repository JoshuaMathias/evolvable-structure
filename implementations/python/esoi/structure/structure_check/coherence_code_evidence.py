"""Code evidence of a uses edge (M2, rule S38): the modules, imports, documents and executable tokens that show one solution uses another (E1 to E5, W1 to W3)."""
from __future__ import annotations

import ast
import os
import posixpath
import re
import sys
import urllib.parse
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Set, Tuple

from esoi.structure.intent_registry import artifacts, kept_facts
from esoi.structure.intent_registry.import_base import import_base, statement_modules
from esoi.structure.intent_registry.parsed_source import decorator_calls, first_string, nodes_of, tree_of
from esoi.structure.intent_registry.tables import glob_re
from esoi.structure.structure_check.coherence_paragraph import id_pattern
from esoi.structure.structure_check.coherence_specs import ids

DOCUMENT_SUFFIXES = (".md", ".markdown", ".mdx")
SKIPPED_FOLDERS = {"node_modules", "__pycache__", "venv", "site-packages", "dist", "build"}
FENCE = re.compile(r"^[ \t]*(```|~~~).*?^[ \t]*\1[^\n]*$|^[ \t]*(```|~~~).*\Z", re.S | re.M)
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
INLINE_CODE = re.compile(r"(`+)[^`\n]*?\1")
INLINE_LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*<?([^)\s>]+)")
REFERENCE_LINK = re.compile(r"^[ \t]{0,3}\[[^\]\n]+\]:[ \t]*<?(\S+?)>?(?:[ \t]+.*)?$", re.M)
INCLUDE = re.compile(r"\{\{#include\s+([^\s}:]+)[^}]*\}\}|\{%[-\s]*include\s+[\"']?([^\s\"'%]+)|^[ \t]*!include[ \t]+(\S+)", re.M)


def document_entries(cell: str) -> List["tuple[str, str]"]:
    """The ``(document path, solution id)`` pairs of a components.csv ``documents`` cell: ``path=solution-id`` entries separated by
    ``;``. An entry with no ``=`` comes back with an empty solution id so a rule can name it."""
    out = []
    for entry in ids(cell):
        path, _, solution = entry.partition("=")
        out.append((path.strip(), solution.strip()))
    return out


def dotted_name(package: str, pkg_dir: Path, file: Path) -> str:
    """The dotted module name of a source file in the package folder (a package's ``__init__`` is the package itself)."""
    parts = [package] + list(file.relative_to(pkg_dir).with_suffix("").parts)
    return ".".join(parts[:-1] if parts[-1] == "__init__" else parts)


def walk_tops(tops) -> List[ast.AST]:
    """Every syntax node under the given top nodes."""
    return [n for top in tops for n in nodes_of(top)]


def node_token(node: ast.AST, prose: Set[int]) -> Optional[str]:
    """The name or string value one syntax node contributes to the executable tokens, or None."""
    if isinstance(node, ast.Constant):
        return node.value if isinstance(node.value, str) and id(node) not in prose else None
    return name_token(node)


def name_token(node: ast.AST) -> Optional[str]:
    """The identifier a name-bearing syntax node contributes, or None."""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.alias)):
        return node.name
    if isinstance(node, (ast.arg, ast.keyword)):
        return node.arg or None
    if isinstance(node, ast.ImportFrom):
        return node.module or None
    return None


def executable_tokens(text: str, tree, nodes=None) -> List[str]:
    """The names and string values the executable code of a Python module holds: identifiers, attributes, imported names,
    parameter and keyword names, and string literals used as values. Docstrings and any other bare string statement are
    documentation and left out, and so is every comment (a comment is not in the syntax tree). A module that does not parse
    falls back to its text with comment lines removed. ``nodes`` limits the walk to those syntax nodes (one solution's classes in
    a module several solutions share)."""
    if tree is None:
        return [line for line in text.splitlines() if not line.lstrip().startswith("#")]
    walked = walk_tops(nodes if nodes is not None else [tree])
    prose = {id(n.value) for n in walked if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)
             and isinstance(n.value.value, str)}
    tokens = [node_token(node, prose) for node in walked]
    return [t for t in tokens if t is not None]


ID_WORD = re.compile(r"(?<![\w@/-])[\w-]+")   # a run of letters, digits and dashes that ``id_pattern`` could find an id in
NAME_WORD = re.compile(r"\w+")


class Words:
    """What a stretch of executable code names: every word an id could be and every identifier, so asking whether it names something is one lookup.
    ``text`` gives the tokens themselves, for the rare name that is no single word."""

    def __init__(self, ids: Set[str], names: Set[str], text: Callable[[], str]):
        self.ids, self.names, self.text = ids, names, text

    def name_id(self, solution_id: str) -> bool:
        """Whether ``id_pattern(solution_id)`` matches."""
        return solution_id in self.ids if ID_WORD.fullmatch(solution_id) else id_pattern(solution_id).search(self.text()) is not None

    def name_any(self, names: Sequence[str]) -> bool:
        """Whether one of the names stands in the code as a whole word."""
        plain = [name for name in names if NAME_WORD.fullmatch(name)]
        others = [name for name in names if not NAME_WORD.fullmatch(name)]
        return not self.names.isdisjoint(plain) or (bool(others) and re.search(r"\b(?:" + "|".join(re.escape(name) for name in others) + r")\b", self.text()) is not None)


def words_of(tokens: List[str]) -> Dict[str, List[str]]:
    return {"ids": sorted({word for token in tokens for word in ID_WORD.findall(token)}), "names": sorted({word for token in tokens for word in NAME_WORD.findall(token)})}


def annotation_parts(arg: ast.arg) -> List[str]:
    """The dotted parts of a parameter's annotation, a quoted one read as its text; none when it has none."""
    return [] if arg.annotation is None else ast.unparse(arg.annotation).replace("'", "").replace('"', "").split(".")


def stretch_facts(text: str, tree, tops: Optional[List[ast.AST]], package: List[str]) -> Dict[str, Any]:
    """What the evidence asks of a module (``tops`` None) or of some of its classes: the words, the modules imported, the names taken from each, and the
    annotations of the constructors' parameters."""
    out: Dict[str, Any] = {**words_of(executable_tokens(text, tree, tops)), "imports": [], "taken": {}, "needs": []}
    if tree is None:
        return out
    found: Set[str] = set()
    taken: Dict[str, Set[str]] = defaultdict(set)
    for node in walk_tops(tops if tops is not None else [tree]):
        found.update(statement_modules(node, package))
        if isinstance(node, ast.ImportFrom):
            taken[import_base(package, node.level, node.module)].update(a.name for a in node.names)
        elif isinstance(node, ast.FunctionDef) and node.name == "__init__":
            out["needs"] += [parts for arg in node.args.args + node.args.kwonlyargs if (parts := annotation_parts(arg))]
    return {**out, "imports": sorted(found), "taken": {base: sorted(names) for base, names in sorted(taken.items())}}


def module_facts(path: Path, dotted: str) -> Dict[str, Any]:
    """Everything the evidence asks of one module, worked out once per content: the whole of it (``module``), each solution's own classes (``regions``), and
    what its text declares."""
    package = dotted.split(".") if path.name == "__init__.py" else dotted.split(".")[:-1]

    def work_out() -> Dict[str, Any]:
        text = path.read_text(encoding="utf-8", errors="replace")
        tree = tree_of(path)
        classes: Dict[str, list] = defaultdict(list)
        for node in (tree.body if tree is not None else []):
            if owner := declared_owner(node):
                classes[owner].append(node)
        return {"parses": tree is not None, "module": stretch_facts(text, tree, None, package),
                "regions": {sid: {**stretch_facts(text, tree, tops, package), "classes": [getattr(node, "name", "") for node in tops]} for sid, tops in classes.items()},
                "implements": sorted(set(re.findall(r"@implementation\(\s*[\"']([\w.-]+)[\"']", text))), "declares": sorted(set(re.findall(r"@solution\(\s*[\"']([\w.-]+)[\"']", text))),
                "assembles": "Assembler(" in text or "assemble_defaults(" in text}
    return kept_facts.of_file("code evidence", path, work_out, SOURCES, package)


def code_names(config, rel: str, solution_id: str, interface: str) -> bool:
    """Whether the executable code of a Python file of the project names the solution by its id or its interface; no for a file that does not parse."""
    path = config.root / rel
    package = config.root / (config.package_dir or config.package or "")
    facts = module_facts(path, dotted_name(config.package, package, path) if config.package and path.is_relative_to(package) else path.stem)
    found = facts["module"]
    words = Words(set(found["ids"]), set(found["names"]), lambda: "\n".join(executable_tokens(path.read_text(encoding="utf-8", errors="replace"), tree_of(path))))
    return facts["parses"] and (words.name_id(solution_id) or bool(interface) and words.name_any([interface]))


SOURCES = [__file__, *(sys.modules[one.__module__].__file__ or "" for one in (id_pattern, import_base, decorator_calls))]   # the code these facts are worked out by


def document_targets(text: str) -> List[str]:
    """The relative targets a markdown document links to or includes: inline and reference links, images, and include directives
    (``{{#include path}}``, ``{% include path %}``, ``!include path``). Fenced code, inline code and HTML comments are not links
    (they show a link, or hold one out of use), so nothing in them counts; URLs and bare anchors are left out. Targets come back
    as written, with any ``#fragment`` or ``?query`` removed."""
    text = HTML_COMMENT.sub(" ", FENCE.sub(" ", text))
    text = INLINE_CODE.sub(" ", text)
    found = INLINE_LINK.findall(text) + REFERENCE_LINK.findall(text)
    found += [x for groups in INCLUDE.findall(text) for x in groups if x]
    out: List[str] = []
    for target in found:
        target = re.split(r"[#?]", target.strip(), maxsplit=1)[0]
        if target and not re.match(r"^([A-Za-z][A-Za-z0-9+.-]*:|//)", target):
            out.append(target)
    return out


def declared_owner(node) -> str:
    """The solution id a class declares through ``@implementation("id", ...)`` or ``@solution("id", ...)``, or ''."""
    return next((found for found in (first_string(deco) for deco in decorator_calls(node, "implementation", "solution")) if found is not None), "")


class Code:
    """Modules of the package, their imports, and which solutions each module carries."""

    def __init__(self, cfg, solutions: Dict[str, Dict[str, str]], implementations: List[Dict[str, str]],
                 selected: Dict[str, Dict[str, str]], components: List[Dict[str, str]] = ()):
        self.root = cfg.root
        self.by_path: Optional[Dict[Path, str]] = None   # module by resolved file path, built when first asked (``module_of``)
        self.read_package(cfg)
        self.imports: Dict[str, Set[str]] = {m: self.inside(facts["module"]) for m, facts in self.facts.items()}
        self.map_modules(solutions, implementations)
        self.shared = {m for m, n in Counter(m for modules in self.modules.values() for m in modules).items() if n > 1 and m in self.files}
        self.owned = self.ownership(cfg, components)
        self.documents = self.document_files(cfg)
        self.document_owners = self.document_ownership(cfg, components, selected)
        self.links: Dict[str, Set[str]] = {d: self.links_of(d) for d in self.document_owners}
        self.read_declarations(solutions, selected)
        self.words: Dict[Tuple[str, Tuple[str, ...]], Words] = {}   # what one user's code names over a set of modules (see ``names_interface``)
        self.held: Dict[str, Dict[str, Set[str]]] = {}   # the maps of owners turned round (see ``inverted``)
        self.importers: Dict[frozenset, Set[str]] = {}   # the modules that import one of a set of modules (see ``bridged_by_third``)

    def read_declarations(self, solutions: Dict[str, Dict[str, str]], selected: Dict[str, Dict[str, str]]) -> None:
        """What the solutions and selected implementations declare: selected modules, interface names, @solution ids, assemblers."""
        self.selected_module = {sid: self.module_of(artifacts.code_of(r)) for sid, r in selected.items() if r}
        self.interface: Dict[str, List[str]] = {sid: ids(r.get("interface_name") or "") for sid, r in solutions.items()}   # every name of the cell, never the cell as one string
        self.declared = {sid for facts in self.facts.values() for sid in facts["declares"]}
        self.assemblers = {m for m, facts in self.facts.items() if facts["assembles"]}

    def read_package(self, cfg) -> None:
        """Find the package's modules and what each one's source says (``module_facts``)."""
        pkg_dir = cfg.root / (cfg.package_dir or cfg.package or "")
        self.files: Dict[str, Path] = {}
        if cfg.package and pkg_dir.is_dir():
            for f in pkg_dir.rglob("*.py"):
                if "__pycache__" not in f.parts:
                    self.files[dotted_name(cfg.package, pkg_dir, f)] = f
        self.facts: Dict[str, Dict[str, Any]] = {m: module_facts(f, m) for m, f in self.files.items()}

    def inside(self, stretch: Dict[str, Any]) -> Set[str]:
        """The modules of the package a stretch of code imports."""
        return {m for m in stretch["imports"] if m in self.files}

    def map_modules(self, solutions, implementations) -> None:
        """Map each solution to the modules its implementation specifications and ``@implementation`` declarations name."""
        self.modules: Dict[str, Set[str]] = defaultdict(set)
        for row in implementations:
            module = self.module_of(artifacts.code_of(row))
            if module and row.get("solution_id"):   # a row of a file with no solution_id column names no solution to map
                self.modules[row["solution_id"]].add(module)
        for m, facts in self.facts.items():
            for sid in facts["implements"]:
                if sid in solutions:
                    self.modules[sid].add(m)

    def ownership(self, cfg, components) -> Dict[str, Set[str]]:
        """{module: solutions its components.csv rows list}, by the same path globs the structure check uses. The package's own
        ``__init__`` is left out: every ``from . import x`` reaches it, so it says nothing about one solution."""
        out: Dict[str, Set[str]] = defaultdict(set)
        relative = {m: f.relative_to(self.root).as_posix() for m, f in self.files.items() if m != cfg.package}   # once per file, not once per row and pattern
        for row in components or ():
            patterns = [glob_re(p) for p in ids(row.get("path", ""))]
            owners = set(ids(row.get("solutions", "")))
            if not owners:
                continue
            for m, rel in relative.items():
                if any(rx.match(rel) for rx in patterns):
                    out[m] |= owners
        return out

    def document_files(self, cfg) -> Dict[str, Path]:
        """{posix path from the root: file} of every markdown document of the project (hidden and vendored folders left out)."""
        out: Dict[str, Path] = {}
        for folder, names, files in os.walk(self.root):
            names[:] = [n for n in names if not n.startswith(".") and n not in SKIPPED_FOLDERS]
            for name in files:
                if name.lower().endswith(DOCUMENT_SUFFIXES):
                    path = Path(folder) / name
                    out[path.relative_to(self.root).as_posix()] = path
        return out

    def document_ownership(self, cfg, components, selected) -> Dict[str, Set[str]]:
        """{document: solutions that own it}. A document is a solution's when a ``components.csv`` row names it in its ``documents``
        cell (``path=solution-id``: the row's path owns the file, this says whose document it is) or when the solution's selected
        implementation names it as its ``filepath``: the document is the implementation. A folder a component owns as a whole
        (``docs/**``) makes no document anyone's. Only documents that exist are counted."""
        out: Dict[str, Set[str]] = defaultdict(set)
        for row in components or ():
            for path, solution in document_entries(row.get("documents", "")):
                if solution and path in self.documents:
                    out[path].add(solution)
        for sid, row in selected.items():
            rel = artifacts.code_of(row or {}).split("::")[0]
            if rel in self.documents:
                out[rel].add(sid)
        return out

    def links_of(self, document: str) -> Set[str]:
        """The documents ``document`` links to or includes, as paths from the root, from its actual markdown links."""
        text = self.documents[document].read_text(encoding="utf-8", errors="replace")
        folder = posixpath.dirname(document)
        out: Set[str] = set()
        for target in document_targets(text):
            target = urllib.parse.unquote(target)
            path = posixpath.normpath(target.lstrip("/") if target.startswith("/") else posixpath.join(folder, target))
            if not path.startswith("..") and path != document:
                out.add(path)
        return out

    def documents_of(self, solution: str) -> Set[str]:
        return self.inverted("documents", self.document_owners).get(solution, set())

    def inverted(self, name: str, owners_of: Dict[str, Set[str]]) -> Dict[str, Set[str]]:
        """``{solution: what it owns}`` of a map of what each file's owners are, turned round once."""
        if name not in self.held:
            self.held[name] = {}
            for one, owners in owners_of.items():
                for solution in owners:
                    self.held[name].setdefault(solution, set()).add(one)
        return self.held[name]

    def linked(self, user: str, used: str) -> bool:
        """A document that only ``user`` owns links to or includes a document that only ``used`` owns. Both ends must be one
        solution's alone: a document several solutions own (a whole ``docs/**`` folder, say) does not say which of them a link
        means, so it is no evidence on either side."""
        mine = {d for d in self.documents_of(user) if self.document_owners[d] == {user}}
        if not mine:
            return False
        theirs = {d for d in self.documents_of(used) if self.document_owners[d] == {used}}
        return any(self.links[d] & theirs for d in mine)

    def owned_by(self, solution: str) -> Set[str]:
        return self.inverted("modules", self.owned).get(solution, set())

    def module_of(self, filepath: str) -> str:
        filepath = (filepath or "").strip().split("::")[0]
        if not filepath.endswith(".py"):
            return ""
        if self.by_path is None:   # each file resolved once, the first module of a path winning as a scan in order would
            self.by_path = {}
            for m, f in self.files.items():
                self.by_path.setdefault(f.resolve(), m)
        full = (self.root / filepath).resolve()
        return self.by_path.get(full, "")

    def own_code(self, solution: str, module: str) -> Dict[str, Any]:
        """What the code of ``solution`` in ``module`` says: the whole module, or, in a module several solutions share, only the classes that solution
        declares there (a module shared by solutions with no class of this one is scored whole)."""
        facts = self.facts[module]
        return facts["regions"].get(solution, facts["module"]) if module in self.shared else facts["module"]

    def own_imports(self, solution: str, module: str) -> Set[str]:
        found = self.own_code(solution, module)
        return self.imports[module] if found is self.facts[module]["module"] else self.inside(found)

    def typed_need(self, user: str, used: str) -> bool:
        """The user's selected implementation module has a constructor parameter annotated with the used's interface class."""
        names, module = self.interface.get(used, []), self.selected_module.get(user, "")
        return bool(names and module) and any(set(names) & set(parts) for parts in self.own_code(user, module)["needs"])

    def imported_by(self, user: str, module: str, used: str, used_modules: Set[str]) -> bool:
        """``user``'s part of ``module`` imports a module of ``used``. A module the used shares with other solutions counts only when
        the import names a class the used declares there or its interface (importing the shared file says nothing about one arm)."""
        for target in self.own_imports(user, module) & used_modules:
            if target not in self.shared:
                return True
            wanted = set(self.interface.get(used, [])) | set(self.facts[target]["regions"].get(used, {}).get("classes", []))
            if set(self.own_code(user, module)["taken"].get(target, [])) & (wanted - {""}):
                return True
        return False

    def names_interface(self, user: str, used: str, modules: Set[str]) -> bool:
        """Executable code of a module of the user names the used's id or its interface class. The words of the user's code are gathered once per set of modules."""
        key = (user, tuple(sorted(modules)))
        if key not in self.words:
            parts = [self.own_code(user, m) for m in key[1]]
            self.words[key] = Words({word for part in parts for word in part["ids"]}, {word for part in parts for word in part["names"]}, lambda: self.text_of(*key))
        return self.words[key].name_id(used) or self.words[key].name_any(self.interface.get(used, []))

    def text_of(self, user: str, modules: Tuple[str, ...]) -> str:
        """The executable tokens of the user's code in the modules, one a line (a name holds no newline, so a match never spans two tokens)."""
        out: List[str] = []
        for m in modules:
            tree = tree_of(self.files[m])
            tops = [node for node in tree.body if declared_owner(node) == user] if tree is not None and m in self.shared else []
            out += executable_tokens(self.files[m].read_text(encoding="utf-8", errors="replace"), tree, tops or None)
        return "\n".join(out)

    def weak_evidence(self, user: str, used: str, mu: Set[str], mc: Set[str]) -> str:
        """The weak evidence (W1 to W3) that ``user`` uses ``used``, or ''."""
        if any(self.imports.get(y, set()) & mc for m in mu for y in self.own_imports(user, m)):
            return "W1"
        if mu & self.assemblers and used in self.declared:
            return "W2"
        return "W3" if self.bridged_by_third(mu, mc) else ""

    def importers_of(self, modules: Set[str]) -> Set[str]:
        key = frozenset(modules)
        if key not in self.importers:
            self.importers[key] = {m for m, imported in self.imports.items() if imported & key}
        return self.importers[key]

    def bridged_by_third(self, mu: Set[str], mc: Set[str]) -> bool:
        """Whether a module outside both sets imports from each of them."""
        return bool((self.importers_of(mu) & self.importers_of(mc)) - mu - mc)

    def evidence(self, user: str, used: str) -> str:
        """The strongest evidence that ``user`` uses ``used`` (E1 to E5, then W1, W2, W3), '' for none, 'n/a' when either end
        has no module."""
        mu, mc = self.modules.get(user, set()), self.modules.get(used, set())
        if not (mu or self.documents_of(user)) or not (mc or self.documents_of(used)):
            return "n/a"
        if self.linked(user, used):
            return "E5"
        if not mu or not mc:
            return ""
        return self.import_evidence(user, used, mu, mc) or self.weak_evidence(user, used, mu, mc)

    def import_evidence(self, user: str, used: str, mu: Set[str], mc: Set[str]) -> str:
        """The import-based evidence (E1 to E4) that ``user`` uses ``used``, or ''."""
        if any(self.imported_by(user, m, used, mc) for m in mu):
            return "E1"
        if self.names_interface(user, used, mu):
            return "E2"
        if self.typed_need(user, used):
            return "E3"
        return "E4" if any(self.through_owned(user, m, used, mc) for m in mu) else ""

    def through_owned(self, user: str, module: str, used: str, used_modules: Set[str]) -> bool:
        """``user``'s part of ``module`` imports a module that only the user's component owns, and that module imports one that only
        the used's component owns (or one the used implements in a file no other solution shares). components.csv is the specification that
        says whose a module is; a module owned by several solutions, a chain through someone else's module and the package
        ``__init__`` are not evidence, because there the import does not say which solution is meant."""
        mine = self.owned_by(user)
        between = [x for x in self.own_imports(user, module) & mine if x != module and self.imports.get(x)]
        if not between:
            return False
        theirs = {m for m in self.owned_by(used) if self.owned[m] == {used}} | {m for m in used_modules if m not in self.shared}
        theirs -= mine
        return any(self.imports[x] & theirs for x in between)

    def import_edges(self, among: Set[str]) -> Set[Tuple[str, str]]:
        return {(a, b) for a in among for b in among
                if a != b and any(self.imports[m] & self.modules.get(b, set()) for m in self.modules.get(a, set()))}
