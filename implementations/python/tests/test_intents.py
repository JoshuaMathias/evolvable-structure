"""Intents as containers: discovery, the rules S28 and S29, the legacy layout and the migration helper."""
import shutil

from conftest import fill_top_intent
from esoi.structure.structure_check import check
from esoi.structure.intent_registry import config, intents, migrate, registry, tables
from esoi.understanding.review_tracker import tracker


def rewrite(path, edit):
    rows, cols = tables.read_csv(path), tables.read_header(path)
    edit(rows, cols)
    tables.write_csv(path, cols, rows)


def add_sub_intent(cfg, opportunities="A creative space the parent solution does not cover."):
    """A sub-intent folder that arises from the scaffold's greet-a-person:live implementation."""
    sub = cfg.structure / "voices"
    sub.mkdir()
    tables.write_csv(sub / "intent.csv", ["intent_id", "name", "vision_statement", "implements", "opportunities", "description", "advantages", "disadvantages", "solution_coherence"],
                     [dict(intent_id="voices", name="Greeting voices", vision_statement="Every greeting is spoken warmly.",
                           implements="greet-a-person:live", opportunities=opportunities, description="Spoken.", advantages="Warm.", disadvantages="Slower.", solution_coherence="Its solutions fit together as one.")])
    rewrite(cfg.structure / "implementations.csv",
            lambda rows, cols: [r.update(sub_intent="voices" if r["implementation_id"] == "greet-a-person:live" else "")
                                for r in rows])
    return sub


def write_intent(folder, intent_id, implements, opportunities="A creative space the parent solution does not cover."):
    folder.mkdir(exist_ok=True)
    tables.write_csv(folder / "intent.csv", ["intent_id", "name", "vision_statement", "implements", "opportunities", "description", "advantages", "disadvantages", "solution_coherence"],
                     [dict(intent_id=intent_id, name=intent_id.title(), vision_statement=f"The {intent_id} are spoken well.",
                           implements=implements, opportunities=opportunities, description="Spoken.", advantages="Warm.", disadvantages="Slower.", solution_coherence="Its solutions fit together as one.")])


def add_solution(cfg, folder, solution_id, implementation, sub_intent=""):
    """A specification solution with one implementation in the intent folder ``folder``, linked both ways to the
    scaffold's problem, ideal and metric."""
    base = next(r for r in tables.read_csv(cfg.structure / "solutions.csv") if r["solution_id"] == "project-structure")
    own = f"{solution_id}-needs-saying"   # a problem of the sub-intent itself: a solution is motivated by one of its own intent's problems
    first = next(r for r in tables.read_csv(cfg.structure / "problems.csv") if r["problem_id"] == "greeting-by-hand")
    tables.write_csv(folder / "problems.csv", tables.read_header(cfg.structure / "problems.csv"),
                     [dict(first, problem_id=own, solution_ids=solution_id, ideal_ids="consistent-greeting")])
    rewrite(cfg.structure / "ideals.csv", lambda rows, cols: [r.update(problem_ids=r["problem_ids"] + f";{own}")
                                                              for r in rows if r["ideal_id"] == "consistent-greeting"])
    row = dict(base, solution_id=solution_id, problem_ids=f"greeting-by-hand;{own}", ideal_ids="consistent-greeting",
               metric_ids="structure-coverage", implementations=implementation, selected=implementation)
    tables.write_csv(folder / "solutions.csv", tables.read_header(cfg.structure / "solutions.csv"), [row])
    impl = dict(implementation_id=f"{solution_id}:{implementation}", solution_id=solution_id, name="By voice", description="Spoken.",
                advantages="Warm.", disadvantages="Slow.", sub_intent=sub_intent)
    tables.write_csv(folder / "implementations.csv", tables.read_header(cfg.structure / "implementations.csv"), [impl])
    rewrite(cfg.structure / "problems.csv", lambda rows, cols: [r.update(solution_ids=r["solution_ids"] + f";{solution_id}")
                                                                 for r in rows if r["problem_id"] == "greeting-by-hand"])
    rewrite(cfg.structure / "metrics.csv", lambda rows, cols: [r.update(solution_ids=r["solution_ids"] + f";{solution_id}")
                                                                for r in rows if r["metric_id"] == "structure-coverage"])


def lines(cfg, rule):
    return [line for line in check.check(cfg) if line.startswith(rule)]


def advised(cfg, rule):
    return [line for line in check.check_all(cfg)[1] if line.startswith(rule)]


def test_the_scaffold_leaves_the_top_intent_and_the_top_solution_to_the_project(tmp_path):
    from esoi.standards.the_standard import scaffold
    scaffold.init(tmp_path, "mine", say=lambda text: None)
    problems = check.check(config.load(tmp_path))
    assert any(line.startswith("S28") and "name, vision_statement" in line for line in problems)
    assert any(line.startswith("S26 R2 project-purpose:") for line in problems) and any("project-purpose: addresses no problem" in line for line in problems)
    assert all("project-purpose" in line or line.startswith(("S28", "S24")) for line in problems)   # nothing else is left to the project but to measure its example
    for name in ("intent.csv", "solutions.csv", "implementations.csv"):
        assert "ESOI" not in (tmp_path / "esoi" / name).read_text()
    fill_top_intent(tmp_path)
    assert {line[:3] for line in check.check(config.load(tmp_path))} == {"S24"}


def test_the_scaffold_has_a_top_solution_whose_implementation_builds_on_the_others(cfg):
    rows = {r["implementation_id"]: r for r in tables.read_csv(cfg.structure / "implementations.csv")}
    assert set(tables.ids(rows["project-purpose:the-project"]["uses_solution_ids"])) == {"greet-a-person", "project-structure", "@esoi/evolve-without-breaking-dependents"}
    structure = rows["project-structure:esoi-specs"]["uses_solution_ids"]
    assert structure == "@esoi/structure-check;@esoi/evolve-way-of-working"   # the structure is one solution inside the top intent, not the top


def test_a_cross_project_use_must_be_written_with_a_project_id(cfg):
    rewrite(cfg.structure / "implementations.csv",
            lambda rows, cols: [r.update(uses_solution_ids="@esoi") for r in rows if r["solution_id"] == "project-structure"])
    assert any("@project_id/solution_id" in line for line in lines(cfg, "S29"))


def test_the_scaffold_is_one_top_intent_with_no_sub_intent(cfg):
    found = intents.discover(cfg)
    assert [i.intent_id for i in found] == ["demo"] and found[0].is_top and cfg.intent_mode
    assert check.check(cfg) == [] and check.notes(cfg) == []


def test_a_sub_intent_arises_from_an_implementation_of_its_parent(cfg):
    add_sub_intent(cfg)
    found = {i.intent_id: i for i in intents.discover(cfg)}
    assert found["voices"].parent == "demo"
    rows = registry.load(cfg).implementations
    assert {r["implementation_id"] for r in rows} >= {"greet-a-person:live"}
    assert not lines(cfg, "S28") and not lines(cfg, "S29")
    assert "intent_id" in tables.read_header(cfg.tracker_dir / "solutions.csv")


def test_a_top_intent_may_leave_opportunities_empty(cfg):
    path = cfg.structure / "intent.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    rows[0]["opportunities"] = ""
    tables.write_csv(path, cols, rows)
    assert not any("opportunities" in line for line in lines(cfg, "S28"))


def test_a_sub_intent_needs_an_opportunity(cfg):
    add_sub_intent(cfg, opportunities="")
    assert any("opportunities" in line for line in advised(cfg, "S28"))   # tracked with its fix, not a failure


def test_a_sub_intent_carries_dependencies_and_every_implementation_field(cfg):
    sub = add_sub_intent(cfg)
    rewrite(sub / "intent.csv", lambda rows, cols: (cols.append("uses_solution_ids"), [r.update(implements="greet-a-person", uses_solution_ids="@lib/other") for r in rows]))
    derived = {r["implementation_id"]: r for r in registry.load(cfg).implementations}["greet-a-person:voices"]
    assert derived["uses_solution_ids"] == "@lib/other" and derived["name"] == "Greeting voices"
    from esoi.structure.intent_registry import sub_intents
    assert any(r["implementation_id"] == "greet-a-person:voices" for r in sub_intents.derived_implementations(cfg))


def test_a_sub_intent_states_the_implementation_fields_a_top_intent_need_not(cfg):
    sub = add_sub_intent(cfg)
    assert not any("is the implementation" in line for line in lines(cfg, "S28"))
    rewrite(sub / "intent.csv", lambda rows, cols: [r.update(implements="greet-a-person", advantages="") for r in rows])
    rewrite(cfg.structure / "implementations.csv", lambda rows, cols: [r.update(sub_intent="") for r in rows])
    assert any("its advantages state that implementation" in line for line in advised(cfg, "S28"))


def test_a_sub_intent_must_implement_an_implementation_that_names_it_back(cfg):
    sub = add_sub_intent(cfg)
    rewrite(cfg.structure / "implementations.csv", lambda rows, cols: [r.update(sub_intent="") for r in rows])
    assert any("names it in `sub_intent`" in line for line in lines(cfg, "S28"))
    rewrite(sub / "intent.csv", lambda rows, cols: [r.update(implements="greet-a-person:ghost") for r in rows])
    assert any("not an implementation specification" in line for line in lines(cfg, "S28"))


def test_the_top_intent_implements_nothing(cfg):
    rewrite(cfg.structure / "intent.csv", lambda rows, cols: [r.update(implements="x:y") for r in rows])
    assert any("top intent" in line for line in lines(cfg, "S28"))


def test_records_of_a_sub_intent_link_anywhere_in_the_tree(cfg):
    sub = add_sub_intent(cfg)
    template_cols = tables.read_header(cfg.structure / "solutions.csv")
    top = next(r for r in tables.read_csv(cfg.structure / "solutions.csv") if r["solution_id"] == "greet-a-person")
    tables.write_csv(sub / "solutions.csv", template_cols, [dict(top, solution_id="speak-it", implementations="", selected="",
                                                                problem_ids="greeting-by-hand",
                                                                ideal_ids="consistent-greeting", metric_ids="structure-coverage")])
    registry_ids = [r["solution_id"] for r in registry.load(cfg).every_solution()]
    assert "speak-it" in registry_ids
    problems = [line for line in check.check(cfg) if "speak-it" in line and line.startswith(("S26", "S29"))]
    assert any("does not list it" in line for line in problems)   # back-links must agree across intents too


def test_ids_are_unique_across_the_tree_and_uses_solution_ids_resolve(cfg):
    rewrite(cfg.structure / "implementations.csv",
            lambda rows, cols: ([r.update(uses_solution_ids="ghost") for r in rows if r["implementation_id"] == "greet-a-person:live"]))
    assert any("'ghost'" in line for line in lines(cfg, "S29"))
    rewrite(cfg.structure / "problems.csv", lambda rows, cols: [r.update(problem_id="greet-a-person") for r in rows[:1]])
    assert any("more than one kind" in line for line in lines(cfg, "S29"))


def test_a_sub_intent_cannot_name_a_grandparents_implementation(cfg):
    voices = add_sub_intent(cfg)
    write_intent(voices / "accents", "accents", "greet-a-person:live")   # an implementation of the top intent, not of voices
    found = {i.intent_id: i.parent for i in intents.discover(cfg)}
    assert found["accents"] == "voices"
    assert any("accents" in line and "not in its parent intent 'voices'" in line for line in lines(cfg, "S28"))


def test_sub_intents_nest_through_the_implementations_of_their_parent_intent(cfg):
    voices = add_sub_intent(cfg)
    add_solution(cfg, voices, "speak-it", "aloud", sub_intent="accents")
    write_intent(voices / "accents", "accents", "speak-it:aloud")
    assert {i.intent_id: i.parent for i in intents.discover(cfg)} == {"demo": "", "voices": "demo", "accents": "voices"}
    assert not lines(cfg, "S28") and not lines(cfg, "S29") and not lines(cfg, "S26")


def test_a_sub_intents_folder_is_named_by_its_intent_id(cfg):
    sub = add_sub_intent(cfg)
    assert not lines(cfg, "S28")
    sub.rename(cfg.structure / "speech")
    assert any("'speech'" in line and "named by its intent_id" in line for line in lines(cfg, "S28"))


def test_the_configured_tracker_folder_is_never_an_intent(repo):
    for folder in ("tracker", "review"):
        write_intent(repo / "esoi" / folder, f"in-{folder}", "")
    default = config.load(repo)
    assert {i.intent_id for i in intents.discover(default)} == {"demo", "in-review"}   # only tracker/ is skipped
    (repo / "esoi.toml").write_text((repo / "esoi.toml").read_text() + 'tracker_folder = "review"\n')
    renamed = config.load(repo)
    assert renamed.tracker_dir == renamed.structure / "review"
    assert {i.intent_id for i in intents.discover(renamed)} == {"demo", "in-tracker"}


def test_a_folder_without_an_intent_file_is_not_an_intent(cfg):
    assert [i.intent_id for i in intents.discover(cfg)] == ["demo"]   # the tracker folder holds records but no intent.csv
    assert (cfg.tracker_dir).is_dir()


TOP = {"purpose-unrecorded", "explicit-purpose", "project-structure", "structure-coverage"}


def make_legacy(repo):
    """Turn the scaffold into the legacy two-level layout: overall records in structure/overall, parent links in place."""
    structure = repo / "esoi"
    overall = structure / "overall"
    overall.mkdir()
    (structure / "intent.csv").unlink()
    shutil.rmtree(structure / "tracker")
    for name, key in (("problems.csv", "problem_id"), ("ideals.csv", "ideal_id"), ("solutions.csv", "solution_id"),
                      ("implementations.csv", "implementation_id"), ("metrics.csv", "metric_id")):
        path = structure / name
        rows, cols = tables.read_csv(path), tables.read_header(path)
        def is_top(r):
            return r[key] in TOP or r[key].startswith("project-structure:") or r[key] == "measure-structure-coverage"
        top = [r for r in rows if is_top(r)]
        rest = [r for r in rows if not is_top(r)]
        if name == "solutions.csv":
            for r in rest:
                r.update(overall_solution_ids="project-structure", parent_problem_ids="purpose-unrecorded", parent_ideal_ids="explicit-purpose")
            cols = cols + ["overall_solution_ids"]
        if name == "implementations.csv":
            for r in top:
                r["selected"] = "yes"
            top_cols = [c for c in cols if c not in ("artifacts", "sub_intent", "uses_solution_ids")] + ["selected"]
            tables.write_csv(overall / name, top_cols, top)
        else:
            tables.write_csv(overall / name, [c for c in cols if not c.startswith("parent_") and c != "overall_solution_ids"
                                              and c not in ("interface_name", "selected", "selected_by", "command")], top)
        tables.write_csv(path, cols, rest)
    (repo / "esoi.toml").write_text((repo / "esoi.toml").read_text() + 'overall = "esoi/overall"\n')
    return repo


def test_the_legacy_layout_still_loads_and_passes_with_one_note(repo):
    make_legacy(repo)
    cfg = config.load(repo)
    assert not cfg.intent_mode
    tracker.write(cfg, registry.load(cfg), say=lambda text: None)
    assert check.check(cfg) == []
    assert any("legacy two-level layout" in line and "migrate-to-intents" in line for line in check.notes(cfg))


def test_migrate_moves_the_overall_network_into_the_top_intent(repo):
    make_legacy(repo)
    cfg = config.load(repo)
    done, manual = migrate.plan(cfg, apply=False)
    assert not (cfg.structure / "intent.csv").exists() and any("intent.csv" in line for line in done)
    migrate.plan(cfg, apply=True)
    (repo / "esoi.toml").write_text((repo / "esoi.toml").read_text().replace('overall = "esoi/overall"\n', ""))
    shutil.rmtree(cfg.structure / "overall")
    after = config.load(repo)
    assert after.intent_mode
    rows = {r["implementation_id"]: r for r in tables.read_csv(after.structure / "implementations.csv")}
    assert set(tables.ids(rows["project-structure:esoi-specs"]["uses_solution_ids"])) == {"greet-a-person", "project-purpose"}
    solution = next(r for r in tables.read_csv(after.structure / "solutions.csv") if r["solution_id"] == "project-structure")
    assert solution["selected"] == "esoi-specs" and "metric_kind" not in solution
    assert "overall_solution_ids" not in tables.read_header(after.structure / "solutions.csv")
    check.write_docs(after, say=lambda text: None)
    unfilled = check.check(after)   # the migration leaves the top intent's name and vision to the project
    assert unfilled and all(line.startswith("S28") and "name" in line and "vision_statement" in line for line in unfilled)
    fill_top_intent(repo)
    assert check.check(after) == []


def test_migrate_reports_a_dependency_it_cannot_place(repo):
    make_legacy(repo)
    cfg = config.load(repo)
    overall = cfg.structure / "overall" / "implementations.csv"
    rewrite(overall, lambda rows, cols: rows.clear())   # the overall solution has no implementation to build on the detailed ones
    done, manual = migrate.plan(cfg, apply=False)
    assert any("project-structure has no implementation" in line and "greet-a-person" in line for line in manual)
    assert not any("turn overall_solution_ids" in line for line in done)


def test_migrate_refuses_where_there_is_nothing_to_migrate(cfg):
    try:
        migrate.plan(cfg)
    except ValueError as exc:
        assert "already exists" in str(exc)
    else:
        raise AssertionError("expected a refusal")


def test_the_old_opportunity_column_gets_a_finding_not_a_crash(cfg):
    path = cfg.structure / "intent.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    tables.write_csv(path, [("opportunity" if c == "opportunities" else c) for c in cols],
                     [{("opportunity" if k == "opportunities" else k): v for k, v in r.items()} for r in rows])
    found = lines(cfg, "S28")
    assert any("old column `opportunity`, renamed `opportunities`" in line for line in found)


def test_a_name_that_is_a_handle_is_informed_as_s46(repo):
    from esoi.structure.structure_check import check
    from esoi.structure.intent_registry import config, tables
    cfg = config.load(repo)
    path = cfg.structure / "solutions.csv"
    rows, header = tables.read_csv(path), tables.read_header(path)
    names = {"greet-a-person": "greet-a-person", "project-structure": "project_structure", "project-purpose": ""}
    keep = {r["solution_id"]: r["name"] for r in rows}
    for r in rows:
        r["name"] = names.get(r["solution_id"], r["name"])
    tables.write_csv(path, header, rows)
    try:
        problems, advisory = check.check_all(config.load(repo))
        found = [line for line in advisory if line.startswith("S46") and "the solution's name" in line]
        assert not [p for p in problems if p.startswith("S46")]
        assert len(found) == 3 and all("a handle, not a name" in line and "next:" in line for line in found)
        assert any("is missing" in line for line in found) and any("kebab-case or snake_case" in line for line in found) \
            and any("the id again" in line for line in found)
    finally:
        for r in rows:
            r["name"] = keep[r["solution_id"]]
        tables.write_csv(path, header, rows)


def test_a_human_name_is_not_informed(repo):
    from esoi.structure.structure_check import check
    from esoi.structure.intent_registry import config
    problems, advisory = check.check_all(config.load(repo))
    assert not [line for line in advisory if line.startswith("S46 greet-a-person")]


def test_s46_covers_problems_and_components_and_the_scaffold_names_them(repo):
    from esoi.structure.structure_check import check
    from esoi.structure.intent_registry import config, tables
    cfg = config.load(repo)
    problems = tables.read_csv(cfg.structure / "problems.csv")
    assert all(r["name"] for r in problems)                                   # esoi init --example scaffolds a name
    components = tables.read_csv(cfg.structure / "components.csv")
    assert all(r["name"] for r in components) and "name" in tables.read_header(cfg.structure / "components.csv")
    path = cfg.structure / "components.csv"
    header = tables.read_header(path)
    keep = [dict(r) for r in components]
    components[0]["name"] = ""
    tables.write_csv(path, header, components)
    try:
        problems_out, advisory = check.check_all(config.load(repo))
        assert any(line.startswith("S46 ") and "the component's name" in line and "is missing" in line for line in advisory)
        assert not [p for p in problems_out if p.startswith("R7")]
    finally:
        tables.write_csv(path, header, keep)


def test_a_sub_intent_may_implement_a_solution_directly(cfg):
    sub = add_sub_intent(cfg)
    rewrite(sub / "intent.csv", lambda rows, cols: [r.update(implements="greet-a-person") for r in rows])
    rewrite(cfg.structure / "implementations.csv", lambda rows, cols: [r.update(sub_intent="") for r in rows])
    assert not lines(cfg, "S28")
    derived = {r["implementation_id"]: r for r in registry.load(cfg).implementations}["greet-a-person:voices"]
    assert derived["sub_intent"] == "voices" and derived["advantages"] == "Warm."
    rewrite(sub / "intent.csv", lambda rows, cols: [r.update(implements="no-such-solution") for r in rows])
    assert any("not a solution" in line for line in lines(cfg, "S28"))


def test_fields_sub_intents_moves_the_implementation_onto_the_intent(cfg):
    from esoi.structure.intent_registry import sub_intents
    sub = add_sub_intent(cfg)
    assert sub_intents.fold_tree(cfg, apply=False) and "implements" in tables.read_csv(sub / "intent.csv")[0]
    assert tables.read_csv(sub / "intent.csv")[0]["implements"] == "greet-a-person:live"
    sub_intents.fold_tree(cfg, apply=True)
    assert tables.read_csv(sub / "intent.csv")[0]["implements"] == "greet-a-person"
    assert "greet-a-person:live" not in {r["implementation_id"] for r in tables.read_csv(cfg.structure / "implementations.csv")}
    assert not sub_intents.fold_tree(cfg, apply=True)
