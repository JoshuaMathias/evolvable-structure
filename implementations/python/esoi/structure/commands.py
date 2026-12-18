"""The sub-commands of the structure container: rules, specifications, template, intent layout, admission, new solutions, versions and hygiene."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from esoi import command_table


def run_check(config, args: argparse.Namespace) -> int:
    from esoi.structure.structure_check.interface import check_run_cli
    from esoi.structure.intent_registry import intents
    with intents.session():
        return check_run_cli(config, args.strict, args.write_docs, findings=args.findings, for_decision=args.for_decision, full=args.full)


def run_rules(config, args: argparse.Namespace) -> int:
    from esoi.structure.structure_check import rules
    for rid, text in rules.summaries(config).items():
        print(f"- **{rid}** {text}" if args.markdown else f"{rid:<5}{text}")
    return 0


def run_structure_quality(config, args: argparse.Namespace) -> int:
    """Print the Structure Quality report of a path, or with ``--compare`` the comparison of two structures (advisory: the exit code is always 0)."""
    from esoi.structure.structure_check.interface import assess_path, compare_refs
    from esoi.structure.structure_quality.interface import compare_lines, report_lines
    if args.compare:
        try:
            result = compare_refs(args.compare[0], args.compare[1], args.path, args.stage, not args.fast)
        except ValueError as exc:
            print(f"esoi: {exc}", file=sys.stderr)
            return 2
        for line in compare_lines(result):
            print(line)
        return 0
    for line in report_lines(assess_path(Path(args.path), args.stage, not args.fast)):
        print(line)
    return 0


def run_template(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.template_sync.interface import sync
    return sync(config, args.source, check=args.action == "check")


def run_milestones(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import milestone_migration
    milestone_migration.migrate_tree(config, args.apply)
    return 0


def run_fields(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import fields, intents
    if args.action == "rename":
        from esoi.structure.intent_registry.specs import load_template
        # the shipped template matches the shipped rename map, so a repository whose own template copy is older still gets the new order
        done = fields.rename_tree([folder for _, folder in intents.folders(config)], load_template(), args.apply)
        for line in done:
            print(line)
        print(f"esoi fields rename: {len(done)} file(s) " + ("renamed" if args.apply else "would change (dry run; pass --apply)") if done
              else "esoi fields rename: specifications already use the current column names")
        return 0
    if args.action == "sub-intents":
        from esoi.structure.intent_registry import sub_intents
        done = sub_intents.fold_tree(config, args.apply)
        for line in done:
            print(line)
        print("esoi fields sub-intents: " + (f"{len(done)} change(s) " + ("made" if args.apply else "planned (dry run; pass --apply)") if done
              else "every sub-intent already implements its parent's solution directly"))
        return 0
    done = fields.migrate_tree([folder for _, folder in intents.folders(config)], args.apply)
    for line in done:
        print(line)
    print(f"esoi fields migrate: {len(done)} file(s) " + ("migrated" if args.apply else "would change (dry run; pass --apply)") if done
          else "esoi fields migrate: specifications already use the current fields")
    return 0


def run_migrate(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import measuring
    plan = measuring.migrate(config, apply=not args.dry_run)
    for line in plan.lines:
        print(line)
    for sid in plan.needs_author:
        print(f"NEEDS AUTHOR {sid}: its approach and milestones are empty, because they cannot be derived from the metric; write them (esoi specs set --by ai {sid} approach ...) "
              "or name a way of measuring that has them in the metric's measuring_solution_ids")
    print(f"esoi migrate metrics: {plan.migrated} metric(s) " + ("would move" if args.dry_run else "moved") + f" their name, purpose and limitations to a measuring solution "
          f"({plan.created} solution(s) " + ("would be created" if args.dry_run else "created") + f", {plan.reused} reused)" if plan.migrated
          else "esoi migrate metrics: no metric holds name, purpose or limitations itself")
    return 0


def run_intent(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.interface import migrate_run_cli
    return migrate_run_cli(config, args.apply)


def specs_sync(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.specify_from_code import declarations
    from esoi.structure.intent_registry import registry
    try:
        done = declarations.sync(config, registry.load(config), declarations.scan(config), args.intent, not args.dry_run)
    except ValueError as exc:
        print(f"esoi: {exc}", file=sys.stderr)
        return 2
    for line in done:
        print(line)
    print("esoi specs sync: " + (f"{len(done)} change(s)" + (" (dry run)" if args.dry_run else ", now fill the text only a person can write; `esoi check` names it") if done else "specifications already match the declarations"))
    return 0


def intent_tree_problems(config) -> list:
    """The problems of the specifications of every intent folder, checked together against the whole intent tree."""
    from esoi.structure.intent_registry import intents, registry
    from esoi.structure.intent_registry.template_sync import template
    from esoi.structure.intent_registry.specs import check_specs, check_headers, tables_of
    loaded, tpl = registry.load(config), template.load_for(config)
    tree = tables_of(loaded)
    every = {e: {r.get(k, "") for r in tree[e]} - {""} for e, k in
             {"problem": "problem_id", "ideal": "ideal_id", "solution": "solution_id",
              "implementation": "implementation_id", "metric": "metric_id"}.items()}
    problems = [line for _, folder in intents.folders(config) for line in check_headers(folder, tpl, approved=config.approved_fields, metric_command=config.metric_command)]
    problems += check_specs(config.structure, tpl, overall=every, tables=tree, retired={"overall_solution_ids"}, scope="the intent tree",
                             approved=config.approved_fields, metric_command=config.metric_command,
                             measure_ids={r.get("applied_id", "") for r in loaded.applied if r.get("kind") == "measure"})
    return problems


def flat_specs_problems(config) -> list:
    """The problems of a repository's single specification folder, checked against its overall ids."""
    from esoi.structure.intent_registry.template_sync import template
    from esoi.structure.intent_registry.specs import check_specs, overall_ids
    overall = overall_ids(config.root / config.overall) if config.overall and (config.root / config.overall).is_dir() else None
    return check_specs(config.structure, template.load_for(config), overall=overall, approved=config.approved_fields, metric_command=config.metric_command)


def specs_check(config, args: argparse.Namespace) -> int:
    problems = intent_tree_problems(config) if config.intent_mode else flat_specs_problems(config)
    for line in problems:
        print(line)
    return 1 if problems else 0


def run_specs(config, args: argparse.Namespace) -> int:
    if args.action in ("where", "show", "set", "edit", "pages", "apply"):
        return run_spec_pages(config, args)
    if args.action == "corrections":
        return run_corrections(config, args)
    if args.action in ("place", "gather"):
        from esoi.structure.intent_registry import registry
        from esoi.structure.intent_registry.interface import besidecode_run_cli
        from esoi.understanding.readable_specs.interface import readme_write
        return besidecode_run_cli(config, "beside" if args.action == "place" else "gather", args.apply,
                                  after_apply=lambda moved: readme_write(moved, registry.load(moved), say=lambda text: None))
    if args.action == "sync":
        return specs_sync(config, args)
    return specs_check(config, args)


def run_corrections(config, args: argparse.Namespace) -> int:
    """``esoi specs corrections [ID] [--since REV [--until REV]] [--calibrate]``: record the owner's corrections of a specification from git, list them, or check them offline."""
    from esoi.structure.intent_registry import corrections
    if args.calibrate:
        from esoi.understanding.specification_writing import learning
        lines, ok = learning.calibrate(config)
        print("\n".join(lines))
        return 0 if ok else 1
    if args.since:
        if not args.target:
            print("esoi: records corrections --since REV needs the id of a specification", file=sys.stderr)
            return 2
        pairs, note = corrections.from_git(config, args.target, args.since, args.until, by=args.by)
        if note:
            print(f"esoi: {note}", file=sys.stderr)
            return 2
        added = corrections.record(config, pairs)
        print(f"{args.target}: {len(pairs)} corrected field(s) between {args.since} and {args.until or 'the working copy'}; {added} newly recorded in {corrections.path_of(config).relative_to(config.root)}")
        return 0
    rows = [r for r in corrections.read(config) if not args.target or r["spec_id"] == args.target]
    for r in rows:
        print(f"{r['spec_id']} {r['field']} ({r['date']}, {r['by']}): {r['before'][:80]!r} -> {r['after'][:80]!r}")
    print(f"{len(rows)} correction(s)")
    return 0


def run_spec_pages(config, args: argparse.Namespace) -> int:
    """``esoi specs where|show|set|edit|pages|apply``: one specification by id, and the pages that show the specifications as documents."""
    from esoi.understanding.specification_correction.interface import spec_commands as commands
    if args.action in ("where", "show", "set", "edit") and not args.target:
        print(f"esoi: records {args.action} needs the id of a specification", file=sys.stderr)
        return 2
    problems = lambda: intent_tree_problems(config) if config.intent_mode else flat_specs_problems(config)
    if args.action == "where":
        return commands.where(config, args.target)
    if args.action == "show":
        return commands.show(config, args.target, args.out)
    if args.action == "set":
        if not args.field or not (args.value or args.from_file):
            print("esoi: records set needs ID FIELD VALUE (or --from-file FILE)", file=sys.stderr)
            return 2
        return commands.set_field(config, args.target, args.field, args.value, args.from_file, args.by, problems, replace_human=args.replace_human)
    if args.action == "edit":
        return commands.edit(config, args.target, args.file, args.prefer, args.by, problems, replace_human=args.replace_human)
    if args.action == "pages":
        return commands.pages(config, args.check)
    return commands.apply(config, args.prefer, args.by, args.dry_run, replace_human=args.replace_human)


def run_admit(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.interface import admit_run_cli
    return admit_run_cli(config, registry.load(config), args.solution, args.name, args.why, args.uses, args.artifact, args.changed,
                         say=lambda text: print(text, file=sys.stderr if text.startswith("esoi:") else sys.stdout))


def run_new(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry.specify_from_code.interface import create
    try:
        written = create(config, args.id, args.intent)
    except ValueError as exc:
        print(f"esoi: {exc}", file=sys.stderr)
        return 2
    for rel in written:
        print(f"wrote {rel}")
    print("next: write the text only you can (esoi check names it), then `esoi check --write-docs`, commit, and "
          "`esoi run <component> --impl simple --record`")
    return 0


def run_version(config, args: argparse.Namespace) -> int:
    """``esoi version``: works without a configuration; ``--record`` needs one."""
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.intent_registry.template_sync.interface import VersionError, record, versioning_report
    try:
        config = config_module.load(args.config)
    except config_module.ConfigMissing:
        config = None
    except config_module.ConfigError as exc:
        print(f"esoi: {exc}", file=sys.stderr)
        return 2
    if args.record:
        if config is None:
            print("esoi: no esoi.toml found to record the template version in", file=sys.stderr)
            return 2
        try:
            print(f"wrote {record(config)} under [records] in {config.source.name}")
        except VersionError as exc:
            print(f"esoi: {exc}", file=sys.stderr)
            return 2
        return 0
    for line in versioning_report(config, args.package_version):
        print(line)
    return 0


def run_hygiene(config, args: argparse.Namespace) -> int:
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.structure_check.interface import HygieneError, allowances_from, hygiene_run_cli
    table = {}
    try:
        table = config_module.load(args.config, Path(args.root)).hygiene
    except config_module.ConfigMissing:
        pass   # a folder with no configuration is scanned with the built-in allowances
    except config_module.ConfigError as exc:
        print(f"esoi: {exc}", file=sys.stderr)
        return 2
    try:
        allow = allowances_from(table)
    except HygieneError as exc:
        print(f"esoi hygiene: {exc}", file=sys.stderr)
        return 2
    return hygiene_run_cli(Path(args.root), args.staged, args.history, allow)


TABLE = """
check | | run every rule
    --strict | action=store_true | also reject results recorded on uncommitted code
    --for-decision | action=store_true | a decision or release depends on the recorded results now: a result that describes older code is then a to-do
    --findings | action=store_true | list every finding of the opt-in rules S36 to S39 with a count per rule (exit 0; they never fail the check)
    --write-docs | action=store_true | regenerate the generated files first
    --full | action=store_true | run every rule group again (the check otherwise replays a group whose inputs have not changed since the last check) and refresh what is remembered
rules | | list the rules
    --markdown | action=store_true |
structure-quality | needs_config=False | score how well a project's code and specifications divide the work (advisory, never fails)
    path | nargs=? default=. | the project (with --compare: the repository that git references are read from)
    --stage | type=int choices=1,2 default=1 | 1: static code and specifications; 2: also co-change mined from git history
    --compare | nargs=2 metavar=BEFORE,AFTER | compare two structures, each a folder or a git reference (a restructuring is kept only when the number holds or rises)
    --fast | action=store_true | leave the flow dimension unmeasured (it reads the specifications and costs most of the time on a large project)
template | | the intent template
    action | choices=sync,check |
    --source | default=None | the SKILL.md-style file holding the template
specs | aliases=records | check, sync, move, find, show, change or edit specifications, and keep the SPECS.md pages and the CSV files in step
    action | nargs=? default=check choices=check,sync,place,gather,where,show,set,edit,pages,apply,corrections | check (default), sync, place, gather; corrections ID: the owner's before and after text of a specification's fields, read from git (--since REV) and recorded, or listed (no --since), and --calibrate: the offline calibration check; where ID: the file and page holding a specification; show ID: it as a document; set ID FIELD VALUE: change one field; edit ID: change it in your editor or from --file; pages: write the SPECS.md pages; apply: write a person's page edits into the CSV files
    target | nargs=? default= | where, show, set, edit: the id of the specification (an intent id too)
    field | nargs=? default= | set: the field to change (its column name, or its name on the page)
    value | nargs=? default= | set: the new text (a list takes `;` between entries)
    --from-file | default= | set: take the new text from this file
    --out | default= | show: write the document to this file
    --file | default= | edit: read the changed document from this file instead of opening an editor
    --prefer | choices=page,records default= | edit, apply: when a field changed on the page and in the specifications, keep the page's or the specifications' text (default: leave it and list it)
    --by | choices=person,ai default=person | set, edit, apply: who made the change; written to the file's reviewed_by column when it has one
    --replace-human | action=store_true | set, edit, apply with --by ai: replace a field a person wrote (listed in human_written_fields); without it such a write is refused
    --check | action=store_true | pages: list the pages that are out of date or hold unapplied edits, writing nothing
    --apply | action=store_true | place, gather: move the specifications (a dry run without it)
    --intent | default=None | sync: the intent whose folder receives new rows (default: the top intent)
    --dry-run | action=store_true | sync: list the rows without writing them
    --since | default= | corrections: the revision that holds the text before the person's change
    --until | default= | corrections: the revision that holds the text after (default: the working copy)
    --calibrate | action=store_true | corrections: check the recorded pairs offline against the brief and the stored ratings (no model call)
admit | | take a newly found technology into the structure, or record a justified change to it
    solution | |
    name | nargs=? default= | the technology (an implementation of the solution)
    --why | required=True | why it is worth measuring, or why the specification changes
    --uses | action=append default=[] metavar=SOLUTION | a solution a composite arm is built over (repeatable)
    --artifact,--filepath | default= | where the implementation exists (a code file or `file::Symbol`, a document, a URL; `--filepath` is the old name), when it does
    --changed | default= | record a change to the specification (interface, merge, split, hierarchy) in the solution's knowledge
new | | create something new from one command
    what | choices=solution |
    id | |
    --intent | default=None | the intent whose folder receives the specifications (default: the top intent)
intent | | the intent layout
    action | choices=migrate |
    --apply | action=store_true | migrate: write the files (without it, only report the plan)
fields | | change the columns of the specifications: the 2026-10-26 split, and the renames kept in data/column_renames.csv
    action | choices=migrate,rename,sub-intents |
    --apply | action=store_true | migrate, rename, sub-intents: write the files (without it, only report the plan)
migrate | | move specifications to the template as it is now: `metrics` moves each metric's name, purpose and limitations to the measuring solution that carries it out (a dry run with --dry-run)
    action | choices=metrics |
    --dry-run | action=store_true | metrics: print the plan and write nothing
milestones | | structured milestones: `migrate` converts each prose milestones cell to keyed milestones without changing a word (see docs/reference/milestones-and-tasks.md)
    action | choices=migrate |
    --apply | action=store_true | migrate: write the files (without it, only report the plan and what could not be parsed)
version | needs_config=False | the package, skill and template versions
    --record | action=store_true | record the library's template version under [records] in esoi.toml
hygiene | needs_config=False | scan for secrets and private data
    --root | default=. |
    --staged | action=store_true |
    --history | action=store_true | also scan every line ever added in git history
"""


def register(sub) -> None:
    """Add this container's sub-commands to the ``esoi`` parser."""
    command_table.register(sub, TABLE, globals())
