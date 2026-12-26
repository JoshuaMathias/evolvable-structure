"""The sub-commands of the understanding container: scaffold, skill, docs, readmes, diagrams, tracker, sheet sync, projects and the specification index."""
from __future__ import annotations

import argparse
import shlex
import sys
from pathlib import Path

from esoi.terminal_text import amount, failure, quoted, sentence
from esoi import command_table


def project_file(folder: Path) -> str:
    """The file that makes a folder an ESOI project already: its ``esoi.toml``, or a ``pyproject.toml`` with a ``[tool.esoi]`` table. Empty when there is none."""
    from esoi.structure.intent_registry import config as config_module
    found = config_module.find(folder) if folder.is_dir() else None
    return found.name if found is not None and found.parent == folder.resolve() else ""


def run_init(config, args: argparse.Namespace) -> int:
    from esoi.standards.the_standard.scaffold import init, init_bare, python_name
    from esoi.structure.library_adoption import written_for_a_person
    target = Path(args.dir)
    named = getattr(args, "config", None)
    if str(args.dir) == "." and named:   # `esoi --config DIR init`: DIR is the folder to write into (never its parent)
        target = Path(named)
        if not target.is_dir():
            print(failure(f"{named} is not a folder that exists. Create it first (`mkdir`), or name it as `esoi init DIR`."), file=sys.stderr)
            return 2
    root = target.resolve()
    if (held := project_file(target)) and not args.force:   # as `git init` does: a second one is no mistake, and changes nothing
        print(f"{root} is already an ESOI project ({held}), so nothing was changed." + (" The example needs a new folder: `esoi init --example FOLDER`." if args.example else ""))
        return 0
    go_there = "" if root == Path.cwd().resolve() else f"  cd {shlex.quote(str(target))}\n"
    if not args.example:
        init_bare(target, args.force, package=args.package if args.package.isidentifier() else python_name(args.package) if args.package else "")
        if written_for_a_person.new_folder(root):
            print(f"Started. What you write down is kept as plain text in this folder.\n\nNext, answer one question at a time:\n{go_there}  esoi next")
            return 0
        print(f"Started an ESOI project in {root}: esoi.toml and the folder esoi/, with nothing to describe yet.\n"
              "What you write goes into about a dozen files: in esoi/ one CSV file each for problems, ideals, solutions, implementations, metrics, knowledge and corrections, and the page SPECS.md; and your results in evaluation/components/results.csv.\n\n"
              f"Next, answer one question at a time:\n{go_there}  esoi next\n\n"
              "Do AI sessions work here too? Add this line to CLAUDE.md or AGENTS.md, so that each one sees what is decided:\n"
              "  Before you plan or change anything, read \"Already decided\" in esoi/README.md, and don't start on what was ruled out or stopped.\n\n"
              "To see a working example, in a folder of its own:\n  esoi init --example ../esoi-example")
        return 0
    mixed = target / python_name(args.package or root.name)
    if any(mixed.glob("*.py")) and not args.force:
        print(failure(f"The package {mixed.name} is yours already, and the example would be mixed into it. Give the example a folder of its own: `esoi init --example ../esoi-example`. To describe what you have: `esoi init`"), file=sys.stderr)
        return 2
    init(target, args.package, args.force)
    print(f"Made a working example in {root}: a small package, its tests and cases, and its specifications in esoi/.\n\n"
          f"Next, commit it, so a result can name the code it measured, and compare its two ways of greeting:\n{go_there}"
          "  git init && git add . && git commit -m Start\n"
          "  esoi run greet_a_person --impl plain --record\n  esoi run greet_a_person --impl greet --record\n  esoi select --promote\n\n"
          "To make it your own project, answer one question at a time:\n  esoi next\n\n"
          "To set the example aside, now or later (it is no longer ranked, selected or checked; its code and cases stay until you delete them):\n  esoi retire greet-a-person --why \"only the example\" --apply")
    return 0


def run_skill(config, args: argparse.Namespace) -> int:
    from esoi.structure.skill_distribution.interface import check, install, sync
    if args.action == "install":
        return install(args.project, args.dest, args.from_dir, args.force)
    if args.action == "sync":
        return sync(config, args.source)
    if args.action == "refresh-examples":
        import os
        from pathlib import Path as P
        from esoi.understanding.readable_specs import field_examples
        source = args.source or os.environ.get("ESOI_SKILL_SOURCE")
        if not source:
            print(failure("Pass --source (else set $ESOI_SKILL_SOURCE)"), file=sys.stderr)
            return 2
        field_examples.refresh_skill_source(config, P(source).expanduser())
        return 0
    return check(config, args.source, args.denylist)


def run_docs(config, args: argparse.Namespace) -> int:
    from esoi.standards.the_standard.interface import run_cli
    if args.action == "wiki" and not args.out:
        print(failure("Pass --out DIR"), file=sys.stderr)
        return 2
    return run_cli(args, Path(args.root).resolve())


def run_readmes(config, args: argparse.Namespace) -> int:
    from esoi.understanding.readable_specs.interface import readme_run_cli
    return readme_run_cli(config, args.check)


def run_diagram(config, args: argparse.Namespace) -> int:
    from esoi.understanding.readable_specs.interface import diagram_run_cli
    return diagram_run_cli(config, args.check)


def run_tracker(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import registry
    from esoi.understanding.review_tracker.interface import tracker_stale, tracker_write
    loaded = registry.load(config)
    if args.action == "build":
        tracker_write(config, loaded)
        return 0
    bad = tracker_stale(config, loaded)
    print("Tracker out of date: " + ", ".join(bad) if bad else "Tracker: ok")
    return 1 if bad else 0


def run_problem_context(config, args: argparse.Namespace) -> int:
    from esoi.understanding.problem_context.interface import run_cli
    return run_cli(config, args)


def run_sheet_sync(config, args: argparse.Namespace) -> int:
    from esoi.understanding.review_tracker.interface import run_cli
    return run_cli(config, args.mode, args.dry_run)


def run_remote(config, args: argparse.Namespace) -> int:
    from esoi.understanding.remote_copy_sync.interface import remote_run_cli
    return remote_run_cli(config, args.mode, args.intent, args.prefer, args.delete, args.dry_run, args.accept_matches)


def spec_index_action(args: argparse.Namespace, index) -> int:
    """``esoi spec index``: print the index as JSON, or write it to ``--out``."""
    import json
    text = json.dumps(index, indent=1, sort_keys=True) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"Wrote {args.out} ({index['n']} entries, digest {index['digest']})")
    else:
        print(text, end="")
    return 0


#: Names a person meets in an act or in a scenario that are not specification ids, and the specification that holds each: the name is found by what it is called, not by its id.
ACT_ALIASES = {"advance-solution": "understand-next-focus", "advance-a-solution": "understand-next-focus", "advance": "understand-next-focus",
               "run-flow": "run-a-solution-flow", "flow-outcome": "run-a-solution-flow", "flow-with-conditions": "run-a-solution-flow", "recover": "run-a-solution-flow",
               "keep-an-artifact-current": "specification-writing", "place-intent": "solution-placement",
               "interpret-request": "start-where-owner-is", "owner-unavailable": "understand-next-focus", "form-metric": "keep-metric-record", "new-metric": "keep-metric-record", "write-code": "override-a-selection", "add-problem": "specification-writing", "budget-out": "run-a-solution-flow", "limit-reached": "run-a-solution-flow", "owners-disagree": "solution-placement", "waiting-for-person": "run-a-solution-flow", "review-after-change": "review-the-impact-of-a-change", "entry": "start-where-owner-is", "life-design": "specify-integrated-self"}


def did_you_mean(index, target: str) -> str:
    """The ids that look like a name no specification has: an act or scenario name (``ACT_ALIASES``), a close spelling, or ids sharing its words."""
    import difflib
    ids = [e["id"] for e in index["entries"]]
    close = difflib.get_close_matches(target, ids, n=3, cutoff=0.6)
    words = {w for w in target.lower().replace("_", "-").split("-") if len(w) > 3}
    shared = [i for i in ids if words and len(words & set(i.lower().split("-"))) >= 1][:3]
    found = list(dict.fromkeys(([ACT_ALIASES[target]] if target in ACT_ALIASES and ACT_ALIASES[target] in ids else []) + close + shared))
    return f"; did you mean: {', '.join(found)}? (`esoi spec show ID --tier 2`)" if found else "; `esoi spec find TEXT` finds one by its words"


def spec_related_action(args: argparse.Namespace, index, config) -> int:
    """``esoi spec related``: the specifications linked to a specification, with the step and link that reach each."""
    from esoi.understanding.spec_search import spec_index
    try:
        hits = spec_index.related(index, args.target, args.depth, max(args.k, 1))
    except KeyError:
        print(failure(f"No specification {args.target!r} in {config.root} (a project's own specifications are read with --config <its folder>){did_you_mean(index, args.target)}"), file=sys.stderr)
        return 2
    by_id = {e["id"]: e for e in index["entries"]}
    print("\n".join(f"{spec_index.line(by_id[h['id']])}  (step {h['depth']} via {h['via']})" for h in hits))
    acts = sorted(a for a, sid in ACT_ALIASES.items() if sid == args.target and a not in ("advance", "advance-a-solution", "entry", "recover"))
    if acts:   # the acts `esoi next` returns that this specification carries out
        print(f"Acts of {args.target} that `esoi next` returns: {', '.join(acts)} (`esoi next SOLUTION_ID` names the one that applies and its exact command)")
        for act in acts:
            if act in ACT_COMMANDS:
                print(f"  {act}: `{ACT_COMMANDS[act]}`")
    return 0


def spec_show_action(config, args: argparse.Namespace, index) -> int:
    """``esoi spec show``: one specification at the asked tier."""
    from esoi.understanding.spec_search import spec_index
    try:
        target = args.target
        if spec_index.get(index, target) is None and ACT_ALIASES.get(target) and spec_index.get(index, ACT_ALIASES[target]) is not None:   # an act's name resolves to the specification that carries it out
            print(f"({target} is an act `esoi next` returns; it is carried out by {ACT_ALIASES[target]})")
            target = ACT_ALIASES[target]
        print(spec_index.show(config, index, target, args.tier))
    except KeyError:
        print(failure(f"No specification {args.target!r} in {config.root} (a project's own specifications are read with --config <its folder>){did_you_mean(index, args.target)}"), file=sys.stderr)
        return 2
    return 0


def spec_prompt_action(config, args: argparse.Namespace) -> int:
    """``esoi spec prompt``: the prompt for one solution's own consideration, formed from its network of specifications."""
    import json
    from esoi.understanding.solution_consideration import solution_prompt
    if not args.target:
        print(failure("`esoi spec prompt` needs a solution id"), file=sys.stderr)
        return 2
    network = solution_prompt.load(config, args.with_specs or (), stale=not args.no_stale)
    try:
        made = solution_prompt.prompt(network, args.target, args.task, solution_prompt.budget_of(config, args.budget), knowledge=args.knowledge)
    except KeyError:
        print(failure(f"No solution {args.target!r} in {config.root} (a prompt is for a solution; `esoi spec show {args.target}` says what it is, if anything; a project's own are read with --config <its folder>)"), file=sys.stderr)
        return 2
    print(json.dumps(made, indent=1) if args.json else made["text"])
    return 0


def print_consider(found, as_list: bool) -> None:
    """The prompts of ``esoi consider``: one line each with ``--list``, else the JSON."""
    import json
    if not as_list:
        print(json.dumps(found, indent=1))
        return
    for item in found["prompts"]:
        print(f"{item['role']} {item['solution_id']}: {item['name']} ({item['chars']} chars; reached by {', '.join(item['reached_by']) or 'name'})")


def run_consider(config, args: argparse.Namespace) -> int:
    """``esoi consider``: one generated prompt per solution a text concerns, and per parent level, as JSON."""
    from esoi.understanding.find_applicable_solution.find_applicable import FinderNotAdopted
    from esoi.understanding.solution_consideration import fan_out, solution_prompt
    from esoi.understanding.spec_search import spec_index
    if not args.text and not args.solution:
        print(failure("`esoi consider` needs the text of a change, a candidate or a request, or --solution ID"), file=sys.stderr)
        return 2
    network = solution_prompt.load(config, args.with_specs or (), stale=not args.no_stale)
    unknown = [s for s in args.solution or () if s not in network.solutions]
    if unknown:
        print(failure(f"No solution {', '.join(unknown)}"), file=sys.stderr)
        return 2
    index = spec_index.cached(config, Path(args.cache)) if args.cache else spec_index.build(config)
    try:
        found = fan_out.consider(network, index, args.text, args.max, solution_prompt.budget_of(config, args.budget), args.arm, args.solution or (), args.knowledge)
    except FinderNotAdopted as missing:
        print(failure(f"{str(missing)[0].upper()}{str(missing)[1:]}. Or name the solutions: `esoi consider TEXT --solution ID`"), file=sys.stderr)
        return 2
    print_consider(found, args.list)
    return 0


def knowledge_cards(config, args: argparse.Namespace) -> int:
    """``esoi knowledge cards SOLUTION``: the solution's stable part as a managed card and each knowledge item as a card, as JSON."""
    import json
    from esoi.understanding.solution_consideration import knowledge, solution_prompt
    network = solution_prompt.load(config, stale=False)
    if args.solution not in network.solutions:
        print(failure(f"No solution {args.solution!r}"), file=sys.stderr)
        return 2
    made = solution_prompt.prompt(network, args.solution, "", solution_prompt.budget_of(config, None))
    cards = [knowledge.stable_card(network, args.solution, made["text"])] + [knowledge.item_card(i) for i in made["knowledge"]]
    print(json.dumps({"cards": cards, "quarantine": [knowledge.item_card(i) for i in made["knowledge_inactive"]]}, indent=1))
    return 0


def still_asked(config, solution_id: str, claim: str) -> str:
    """What to do when a claim was kept, but isn't read as the answer to what is still asked before the solution is tried; blank when it answers a question, or none is open."""
    from esoi.optimization.keep_metric_record import specify_acts
    from esoi.optimization.leaderboard import noted_by_hand
    open_ = None if noted_by_hand.question_of(claim)[0] else specify_acts.question_before_trying(config, solution_id)
    return f"Kept as a remark, not as an answer. Still asked: {open_['question']} If this was the answer, begin it with its question:\n  {open_['command']}" if open_ else ""


def run_knowledge(config, args: argparse.Namespace) -> int:
    """``esoi knowledge``: add one item, migrate free-text Knowledge cells, list items, or export cards."""
    from esoi.optimization.keep_metric_record import understood
    from esoi.optimization.leaderboard import noted_by_hand
    from esoi.understanding.solution_consideration import knowledge
    if args.action == "cards":
        return knowledge_cards(config, args)
    if args.action == "migrate":
        for line in knowledge.migrate(config, args.apply):
            print(line)
        print("Applied" if args.apply else "Dry run: add --apply to write")
        return 0
    if args.action == "add":
        remark = knowledge.unchecked_evidence(args.kind, args.source)
        if not args.apply:   # a dry run, like every other command that writes a specification
            where = args.solution or args.intent
            word = args.kind or "knowledge"
            print(f"Would add {'an' if word[0] in 'aeiou' else 'a'} {word} item" + (f" on {where}" if where else "") + f": {args.claim!r} (source: {args.source or 'none'}); add --apply to write it")
            if remark:
                print(f"Note: {remark}")
            return 0
        try:
            found, created = knowledge.add(config, {"claim": args.claim, "kind": args.kind, "source": args.source,
                                                    "solution_ids": [args.solution or args.intent] if (args.solution or args.intent) else [], "expiration": args.expiration,
                                                    "perspective": args.perspective, "context": args.context})
        except ValueError as exc:
            print(failure(f"{exc}"), file=sys.stderr)
            return 2
        if created and args.solution and (key := noted_by_hand.question_of(args.claim)[0]) and key != "never":      # the newest answer to a question holds; of what must not happen, all of it
            understood.keep(config, args.solution, args.claim)
        print(f"{'Added' if created else 'Already held:'} {found}")
        for line in understood.said_back(args.solution or args.intent, args.claim):
            print(line)
        if args.solution and (args.kind or "best guess").strip().lower() in knowledge.KINDS:
            print(knowledge.link(config, args.solution, found) or f"Listed under {args.solution}" + ("; its page (SPECS.md) shows it after `esoi check --write-docs`" if config.has_code else ""))
            if created and not config.has_code and (still := still_asked(config, args.solution, args.claim)):
                print(still)
        if remark:
            print(f"Note: {remark}")
        return 0
    for item in knowledge.all_items(config):
        if not (args.solution or args.intent) or (args.solution or args.intent) in item["solution_ids"]:
            print(knowledge.line(item))
    return 0


def run_spec(config, args: argparse.Namespace) -> int:
    """``esoi spec``: build, search and read the specification index (no model is called)."""
    from esoi.understanding.spec_search import spec_index
    if args.action == "prompt":
        return spec_prompt_action(config, args)
    index = spec_index.cached(config, Path(args.cache)) if args.cache else spec_index.build(config)
    if args.action == "intent":
        for entry in spec_index.of_intent(index, args.target):
            print(spec_index.line(entry))
        return 0
    if args.action == "index":
        return spec_index_action(args, index)
    if not args.target:
        print(failure(f"`esoi spec {args.action}` needs a {'specification id' if args.action == 'show' else 'use case text'}"), file=sys.stderr)
        return 2
    if args.action == "find":
        from esoi.understanding.find_applicable_solution import find_applicable
        from esoi.understanding.find_applicable_solution.lexical_finder import lexical_finder
        try:
            find_applicable.adopted()
        except find_applicable.FinderNotAdopted:   # no finder adopted: the default lexical one answers, and says so
            find_applicable.adopt(lexical_finder)
            print("(no finder is adopted: the default lexical finder ranks by shared words; the hub of hubs' finding is better)")
        print(spec_index.render_scan(index, spec_index.find_specs(index, args.target, args.k, args.expand)))
        return 0
    if args.action == "related":
        return spec_related_action(args, index, config)
    return spec_show_action(config, args, index)


POOR_MATCH = 0.5   # below this likelihood a candidate is shown, but the create act is offered with it


ACT_COMMANDS = {"owners-disagree": 'esoi place INTENT --solution ID --by NAME --apply   (a placement), or esoi disagree SPEC_ID FIELD --answer "TEXT" --by NAME --apply   (a field); esoi place INTENT --show / esoi disagree SPEC_ID lists the answers', "new-metric": 'esoi new metric SOLUTION_ID "WHAT IT MEASURES, as a share or a count" --apply   (then: esoi metric compose SOLUTION_ID --use METRIC_A:0.6,METRIC_B:0.4 --apply)', "form-metric": 'esoi new metric SOLUTION_ID "WHAT IT MEASURES, as a share or a count" --apply   (or: esoi specs add INTENT metric "TEXT" --solution SOLUTION_ID --apply); then, to combine other metrics with weights: esoi metric compose SOLUTION_ID --use METRIC_A:0.6,METRIC_B:0.4 --apply',
                "write-code": "esoi new implementation SOLUTION_ID NAME --apply", "add-problem": 'esoi specs add INTENT problem "WHAT GOES WRONG WITHOUT IT" --apply'}


def route_by_act(text: str, found: list):
    """An act `esoi next` returns is named in a request when every word of its name is there, or a word that means the same (owners-disagree: collaborators who disagree): its solution is raised to the top
    with the act named, so the request reaches the command that handles it. One rule for every act; the words come from the act's own name and the shared synonym table."""
    from esoi.understanding.find_applicable_solution.lexical_finder import stems
    wanted = stems(text)
    hits = []
    for act, sid in ACT_ALIASES.items():
        words = [w for w in act.split("-") if w not in ("or", "of", "the", "a", "an", "to", "and")]
        if len(words) >= 2 and all(stems(w) <= wanted or stems(w) & wanted for w in words):
            hits.append((act, sid))
    named: dict = {}
    for act, sid in hits:
        named.setdefault(sid, []).append(act)
    for sid, act_names in named.items():   # one entry for a solution, naming every act of it the request names
        found = [dict(c) for c in found if c["id"] != sid]
        found.insert(0, {"id": sid, "likelihood": 0.7, "adapting_parameter": "", "act": act_names[0], "acts": act_names})
    return found, hits


def with_vocabulary(config, entries: list, decided: dict) -> list:
    """Each solution entry with ``vocab``: the words of its description, usage notes, inputs, outputs and effects and of its implementations' descriptions (where the commands it carries are written), so a
    request in the words of how it is used finds it, and what was decided about it (``decided``). The same rule for every solution; nothing is written per request."""
    from esoi.structure.intent_registry import registry as registry_module
    loaded = registry_module.load(config)
    impls: dict = {}
    for r in loaded.implementations:
        impls.setdefault(r.get("solution_id", ""), []).append(" ".join(str(r.get(k, "")) for k in ("name", "description", "advantages")))
    rows = {r.get("solution_id", ""): r for r in loaded.every_solution()}
    out = []
    for e in entries:
        row = rows.get(e["id"])
        if row is None or e.get("kind") != "solution":
            out.append(e)
            continue
        acts = " ".join(a.replace("-", " ") for a, sid in ACT_ALIASES.items() if sid == e["id"])   # the acts `esoi next` returns that this solution carries out
        vocab = " ".join([str(row.get(k, "")) for k in ("description", "usage_notes", "inputs", "outputs", "effects", "measures_of_success")] + impls.get(e["id"], []) + [acts])
        vocab += "".join(" " + line for line in decided[e["id"]].lines()) if e["id"] in decided else ""   # a job that was ruled out finds the decision about it
        out.append(dict(e, vocab=vocab, command_bearing="esoi " in vocab))
    return out


def run_find_unguarded(config, args: argparse.Namespace) -> int:
    """``esoi find TEXT``: candidate solutions of this project for a job in its own words, best first; with none, the next act (create one by the Specify loop)."""
    import json
    from esoi.understanding.find_applicable_solution import find_applicable
    from esoi.understanding.find_applicable_solution.lexical_finder import NO_CANDIDATE_BELOW, lexical_finder
    from esoi.understanding.spec_search import spec_index
    index = spec_index.build(config)
    from esoi.understanding.solution_consideration.knowledge import archived_ids
    retired = archived_ids(config)
    index = dict(index, entries=[e for e in index["entries"] if e["id"] not in retired])   # a retired specification is not offered as a candidate
    from esoi.structure.intent_registry import registry as registry_module
    from esoi.understanding.readable_specs import already_decided
    loaded = registry_module.load(config)
    decided = already_decided.decisions(config, loaded)
    index = dict(index, entries=with_vocabulary(config, index["entries"], decided))
    adopted = True
    try:
        finder = find_applicable.adopted()
    except find_applicable.FinderNotAdopted:
        finder, adopted = lexical_finder, False
    found = [c for c in find_applicable.find(index["entries"], args.text, count=args.k, finder=finder) if c["likelihood"] >= NO_CANDIDATE_BELOW]
    found, acts_hit = route_by_act(args.text, found)
    known_ids = {e["id"] for e in index["entries"]}
    found = [c for c in found if c["id"] in known_ids]   # an act's solution that this project does not have is not offered
    by_id = {e["id"]: e for e in index["entries"]}
    top = next((e["id"] for e in index["entries"] if e["kind"] == "intent" and not e.get("refs")), "") or next((e["id"] for e in index["entries"] if e["kind"] == "intent"), "")
    nothing = {"kind": "create-solution", "applies": "specification-writing", "parameters": {"specification_type": "solutions"},
               "command": f'esoi specs add {top or "INTENT_ID"} solution {quoted(args.text)}', "holder": {"type": "", "name": ""},
               "text": f"no solution of this project does this yet: create one through the Specify loop. Dry run: `esoi specs add {top or 'INTENT_ID'} solution {quoted(args.text)}` (add --apply to write), then `esoi next NEW_SOLUTION_ID` (the id `specs add` prints) names the field to fill in"}
    how = ("the adopted finder" if adopted else "the default lexical finder (it ranks by words shared with each solution's name, purpose and approach; it cannot tell that different words mean the same thing, and the hub of hubs' finding is better; adopt one with ESOI_FINDER=module:function)")
    from esoi.understanding.find_applicable_solution.lexical_finder import stems
    life = bool(stems(args.text) & {"life", "area", "balanc", "whole", "health"} - {"health"}) or "my life" in args.text.lower()   # wording about a life, its areas or balance is Life Design: the integrated self
    life_route = 'esoi intent design NAME --vision "WHAT YOU WANT YOUR LIFE TO BE" --areas "A;B;C" --apply   (a dry run without --apply; --seed writes a labelled default of four areas)'
    by_entry = {e["id"]: e for e in index["entries"]}
    top = found[0] if found else None
    clear = bool(top) and by_entry.get(top["id"], {}).get("command_bearing") and top["likelihood"] >= 0.25 and (len(found) < 2 or top["likelihood"] - found[1]["likelihood"] >= 0.1)   # a command-bearing top hit well ahead of the rest counts
    poor = not found or (max(c["likelihood"] for c in found) < POOR_MATCH and not clear)   # a poor match is not an answer: the way to create one is named beside the candidates
    nothing["new_solution_dry_run"] = f'esoi new solution SOLUTION_ID'
    nothing["new_intention_dry_run"] = f'esoi intent add NAME --vision {quoted(args.text)}'
    said = already_decided.settled_for(args.text, [c["id"] for c in found], decided, config, loaded)
    settled = bool(said.ruled_out or said.noted or said.decided and not poor)
    found = [dict(c, decided=said.by_candidate[c["id"]]) if c["id"] in said.by_candidate else c for c in found]
    if args.json:
        print(json.dumps({"finder": "adopted" if adopted else "lexical", "candidates": found, "act": nothing if poor and not settled else None, "ruled_out": said.ruled_out, "noted": said.noted, "otherwise": nothing, "poor_match": poor, "life_design": life_route if life else None}, indent=1))
        return 0
    print(f"Candidates for {args.text!r}, found by {how}:")
    for c in found:
        print(f"  {c['likelihood']:.2f}  {c['id']}: {by_id[c['id']].get('title', '')}" + (f"  (handled by the act `{c['act']}`: `esoi next INTENT_OR_SOLUTION_ID` returns it" + (f"; the command: `{ACT_COMMANDS[c['act']]}`" if c["act"] in ACT_COMMANDS else " with its exact command") + ")" if c.get("act") else ""))
        for line in c.get("decided", ()):
            print(f"        {line}")
    if not found:
        print("  None")
    if settled:
        if said.ruled_out:
            print("\n".join(["This was stopped, or something with it must not happen:" if any(line.startswith(already_decided.STOPPED) for line in said.ruled_out) else "This was ruled out already:", *(f"  {line}" for line in said.ruled_out), "Don't start on it before whoever answers for it has decided (`esoi override`)." if any(line.startswith(already_decided.STOPPED) for line in said.ruled_out) else "Don't start on it. If something has changed, ask whoever decided; they change it with `esoi override`."]))
        if said.noted:
            print("\n".join(["Already noted about this. Read it before you start:", *(f"  {line}" for line in said.noted)]))
        if not said.ruled_out and not said.noted:
            print("This is decided already, so there is nothing to create or to choose. To change it, whoever decided uses `esoi override`.")
        return 0
    if found and not poor:
        print(f"To use one instead of writing it again: `esoi apply SOLUTION_ID --to {nothing['command'].split()[3]}` shows its question and its parameters")
    if life:
        print(f"This is about a life, its areas or its balance: that is Life Design (Specify an integrated self). Run: `{life_route}`")
    if poor:
        print(("" if not found else "If what is decided above covers it, there is nothing to create. If not: " if said.by_candidate else f"The best match is below {POOR_MATCH:.2f}, so it is probably not what you want. ") + sentence(nothing["text"]).rstrip(". ") +
              f". Or: a new solution with code, `{nothing['new_solution_dry_run']}` (a dry run; add --apply), or a new intention, `{nothing['new_intention_dry_run']}` (a dry run; add --apply). "
              "Which fits is for you or a model to choose; ESOI reads no words.")
    return 0


def projects_init(projects, home, args: argparse.Namespace) -> int:
    made = projects.init(home)
    print(f"{home}: " + (", ".join(made) + " created" if made else "already set up"))
    return 0


def projects_add(projects, home, args: argparse.Namespace) -> int:
    if not args.target:
        print(failure("`esoi projects add` needs a path or URL"), file=sys.stderr)
        return 2
    try:
        row = projects.add(home, args.target, args.id, args.name, args.vision, args.kind, args.specifications,
                           args.start_here, args.relations, args.notes, args.replace)
    except ValueError as exc:
        print(failure(f"{exc}"), file=sys.stderr)
        return 2
    print(f"Added {row['project_id']} ({row['kind']}, {row['location']})")
    if not projects.resolve([row])[0]["vision_statement"]:
        print("Note: no vision statement found in the project's top intent.csv; add one there (or with --vision --replace)")
    return 0


def projects_list(projects, home, args: argparse.Namespace) -> int:
    for line in projects.render_list(projects.resolve(projects.read_projects(home))):
        print(line)
    return 0


def projects_check(projects, home, args: argparse.Namespace) -> int:
    bad = projects.check(home)
    for line in bad:
        print(line)
    print("Projects: " + (amount(len(bad), 'problem') if bad else "ok"))
    return 1 if bad else 0


def projects_index(projects, home, args: argparse.Namespace) -> int:
    print(f"Wrote {projects.index(home)}")
    return 0


def projects_where(projects, home, args: argparse.Namespace) -> int:
    found = projects.where(home, Path(args.target or "."))
    if found is None:
        print("No listed project contains that path")
        return 1
    for line in projects.render_where(found):
        print(line)
    return 0


PROJECT_ACTIONS = {"init": projects_init, "add": projects_add, "list": projects_list, "check": projects_check,
                   "index": projects_index, "where": projects_where}


def run_projects(config, args: argparse.Namespace) -> int:
    """``esoi projects``: the one place the index folder is resolved from ``ESOI_HOME``."""
    import os
    from esoi.understanding.local_application_index.interface import projects
    home = projects.resolve_home(os.environ, Path.home())
    return PROJECT_ACTIONS[args.action](projects, home, args)


TABLE = """
init | needs_config=False | Start a project: esoi.toml and the folder esoi/, nothing else (with --example: a small working example)
    dir | nargs=? default=. | The folder of the project (default: this one)
    --example | action=store_true | Write a small working example to run and change: a package, its tests, cases and specifications
    --no-example | action=store_true hidden=True |
    --package | default= | The name of the project's Python package; with --example, the package to write (default: the folder's name)
    --force | action=store_true | Overwrite files that exist
skill | | The public copy of the author's skill
    action | choices=sync,check,install,refresh-examples |
    --source | default=None | For sync, check, refresh-examples: the author's skill folder (else $ESOI_SKILL_SOURCE)
    --denylist | default=None | For check: a file of private terms (else $ESOI_SKILL_DENYLIST)
    --project | default=None | For install: a project folder; the skill goes in its .claude/skills
    --dest | default=None | For install: a skills folder of another agent
    --from | dest=from_dir default=None | For install: a skill folder to install instead of the bundled one
    --force | action=store_true | For install: replace a different skill already there
readmes | | Write the README of every intent folder from its specifications (at a glance, with the diagram and links)
    --check | action=store_true | Only report the READMEs that are out of date
diagram | | Draw each intent's solution diagram (Mermaid) from the solutions' outputs and the implementations' dependencies
    --check | action=store_true | Only report the diagrams that are out of date
tracker | | The review tracker
    action | choices=build,check |
problem-context | | What real signals each intent's problems rest on, the order they support, and the gathered signals no problem explains (reads only; no model)
    intent | nargs=? default= | One intent (default: every intent with problems)
    --signals | default= | A CSV of gathered signals: when, source, text, and problem_ids or set_aside once decided
    --json | action=store_true | The report as JSON
sheet-sync | | Sync the tracker with a Google Sheet
    mode | choices=sync,push,pull,check |
    --dry-run | action=store_true |
remote | | Keep one intent's specifications in step, both ways, with a remote copy people edit elsewhere (the adapter in [remote] of esoi.toml)
    mode | choices=status,pull,push,sync | For status: what differs and what each direction would do, writing nothing; pull: write the remote's changes here; push: send ours; sync: both
    --intent | default= | The intent whose specifications are synced (default: the top intent)
    --prefer | choices=remote,local default=remote | When a field changed on both sides, keep the remote's text (default, the person's) or ours; the other is printed and kept in a conflicts report
    --delete | action=store_true | Also delete a specification deleted on the other side (without it the run says what it would delete)
    --dry-run | action=store_true | For pull, push, sync: report what would be written and write nothing
    --accept-matches | action=store_true | A first sync matched specifications by type and name: write after you have read the matches
projects | needs_config=False | The local ESOI index: the projects ESOI is applied to on this machine
    action | choices=init,add,list,check,index,where |
    target | nargs=? default=None | For add: a local path or URL; where: a path (default: the current folder)
    --id | default= | For add: the project id (default: from the name)
    --name | default= |
    --vision | default= | For add: the vision statement (default: from the project's top intent)
    --kind | default= choices=,repository,folder,file,board |
    --specifications | default= | For add: where its ESOI specifications are, relative to the location
    --start-here | default= | For add: the file to read first when applying ESOI there
    --relations | default= | For add: ';'-separated kind:project_id (uses, used-by, sub-intent-of, example-of, related)
    --notes | default= |
    --replace | action=store_true | For add: update a project that is already listed
spec | | The specification index: a deterministic, non-AI map of the specifications
    action | choices=index,find,show,related,intent,prompt |
    target | nargs=? default= | For find: the words of the use case or input; show, related, prompt: a specification id
    -k | type=int default=8 | For find: how many specifications to return
    --expand | type=int default=0 | For find: linked specifications to add per hit
    --tier | type=int default=1 choices=0,1,2 | For show: 0 one line, 1 plus summary and links, 2 the full specification
    --out | default=None | For index: write the JSON here instead of printing it
    --depth | type=int default=1 | For related: how many link steps to follow
    --cache | default=None | Read the index from this file when the specifications have not changed, else rebuild it there
    --task | default= | For prompt: the change, candidate or request the pass considers
    --budget | type=int default=None | For prompt: the size budget in characters (default: [consider] budget, else 24000)
    --with | dest=with_specs action=append | For prompt: a CSV of findings or candidates to join the prompt (repeatable; esoi.toml [[consider.records]] declares them for good)
    --json | action=store_true | For prompt: print the prompt with its sections, what was cut and its knowledge items, as JSON
    --knowledge | default=candidates choices=candidates,ranked,none | For prompt: candidates beside the text for your retrieval, ranked into the text, or none
    --no-stale | action=store_true | For prompt: skip the check of which results describe older code (faster)
consider | | One generated prompt per solution a change, candidate or request concerns, and per parent level, as JSON
    text | nargs=? default= | The change, candidate or request
    --solution | action=append | Name the solution instead of classifying the text (repeatable)
    --max | type=int default=5 | How many relevant solutions to return before their parents
    --arm | default= choices=,index_with_links,lexical_index | The Solution Relevance arm that classifies the text (default: the selected one)
    --budget | type=int default=None | The size budget of each prompt in characters
    --with | dest=with_specs action=append | A CSV of findings or candidates to join the prompts (repeatable)
    --list | action=store_true | Print one line per prompt instead of the JSON
    --knowledge | default=candidates choices=candidates,ranked,none | Knowledge items beside each prompt for your retrieval, ranked into it, or none
    --no-stale | action=store_true | Skip the check of which results describe older code (faster)
    --cache | default=None | Read the index from this file when the specifications have not changed, else rebuild it there
find | | Candidate solutions of this project for a job in its own words, best first; with none, the act that creates one
    text | | The job, in its own words
    -k | dest=k type=int default=5 | How many candidates at most
    --json | action=store_true | The candidates and the act as data
knowledge | | Knowledge specifications: one row per piece of knowledge, linked to solutions (knowledge.csv beside problems.csv)
    action | nargs=? default=list choices=list,add,migrate,cards | What to do (default: list)
    --solution | default= | For list: only this solution's; add: the solution it is known about, whose page then lists it; cards: the solution whose cards to export
    --intent | default= | For add: attach the item to an intent instead (what exists already for a project under way, before any solution exists); list: only this intent's
    --claim | default= | For add: what is known, in one sentence. A way that was ruled out goes with `esoi override SOLUTION --ruled-out "WHAT: WHY"`
    --kind | default= | For add: a chosen assumption, a best guess (the default), evidence, a theory, a perspective or a lesson
    --source | default= | For add: where it comes from, so another person can check it, written result:<component>/<arm>@<date>, url:<address> grade <A-D>, person:<who>, <date>: "<words>", or mistake:<id>
    --perspective | default= | For add: from whose perspective it holds (optional)
    --context | default= | For add: in what context (population, conditions, time) it holds (optional)
    --expiration | default= | For add: the date it must be re-confirmed by (YYYY-MM-DD)
    --apply | action=store_true | For migrate: write the rows and replace each Knowledge cell with its ids (a dry run without it)
docs | needs_config=False | The four-category docs standard, and the wiki generated from it
    action | choices=check,wiki |
    --root | default=. |
    --docs-dir | default=docs |
    --out | default=None | For wiki: the folder to write the pages into
    --repo-url | default=None | For wiki: the repository's web address (default: its origin remote)
    --branch | default=main |
    --extra | action=append | For wiki: a markdown file outside docs/ to include as a page (repeatable)
    --check | action=store_true | For wiki: fail when a page is not linked from the start page
    --push | default=None metavar=WIKI_GIT_URL | For wiki: commit and push the pages to this wiki repository
"""


def register(sub) -> None:
    """Add this container's sub-commands to the ``esoi`` parser."""
    command_table.register(sub, TABLE, globals(), {"skill": {"needs_config": lambda args: args.action != "install"}})


def run_find(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import intents
    try:
        with intents.session():      # it only reads, and what was decided is asked of every solution
            return run_find_unguarded(config, args)
    except (ValueError, KeyError, TypeError, OSError, ImportError) as error:
        print(failure(f"`esoi find` could not do that: {error} ({type(error).__name__})"), file=sys.stderr)
        return 2
