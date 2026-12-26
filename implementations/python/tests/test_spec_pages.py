"""The specification pages: every specification as a document with links, edited by a person and written back to the CSV files without overwriting either side."""
import re
from pathlib import Path

from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import intents, registry, rowedit
from esoi.structure.intent_registry.tables import read_csv
from esoi.understanding.readable_specs import spec_fields as rf
from esoi.understanding.specification_correction import spec_page, spec_page_commands as commands
from esoi.understanding.specification_correction import spec_page_sync as sync
from test_beside_code import beside

SAY = lambda text: None  # noqa: E731


def written(cfg):
    """Write every page (a fresh repository has none) and return the final comparison."""
    return sync.sync(cfg, lambda: registry.load(cfg), "write", say=SAY)


def page_of(cfg, folder=None):
    return (folder or cfg.structure) / spec_page.PAGE


def edit_page(cfg, folder, old, new):
    path = page_of(cfg, folder)
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def anchors_of(text):
    """The anchors GitHub gives the headings of a page, read from the page's own text (a repeated heading gets -1, -2)."""
    seen, out = {}, set()
    for heading in re.findall(r"^#{1,6} (.+?)\s*$", text, re.M):
        base = spec_page.slug(heading)
        n = seen.get(base, 0)
        seen[base] = n + 1
        out.add(base if not n else f"{base}-{n}")
    return out


def test_a_fresh_page_matches_its_specifications_and_reads_back_without_a_change(cfg):
    folder, after = beside(cfg)
    found = written(after)
    assert found and all(not (p.human or p.conflicts or p.problems or p.stale) for p in found)
    assert page_of(after, folder).is_file() and page_of(after).is_file()
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []


def test_every_link_of_every_page_has_a_target_that_exists(cfg):
    folder, after = beside(cfg)
    written(after)
    pages = list(after.root.rglob(spec_page.PAGE))
    assert len(pages) >= 2
    links = 0
    for page in pages:
        for target in re.findall(r"\]\(([^)\s]*)\)", page.read_text(encoding="utf-8")):
            path, _, anchor = target.partition("#")
            dest = (page.parent / path).resolve() if path else page
            assert dest.is_file(), f"{page}: {target}"
            if anchor:
                assert anchor in anchors_of(dest.read_text(encoding="utf-8")), f"{page}: {target}"
            links += 1
    assert links > 10


def test_a_field_a_person_edits_is_applied_alone_and_the_page_is_regenerated(cfg):
    folder, after = beside(cfg)
    written(after)
    before = (folder / "solutions.csv").read_text().splitlines()
    cell = read_csv(folder / "solutions.csv")[0]["purpose"]
    edit_page(after, folder, f"**Purpose:** {cell}", "**Purpose:** Say hello\n  aloud, in\n  a warm voice.   ")
    seen = sync.plans(after, registry.load(after))
    assert sum(p.human for p in seen) == 1
    assert any("not applied" in line for line in sync.problems_of(seen, after))
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    now = (folder / "solutions.csv").read_text().splitlines()
    assert sum(a != b for a, b in zip(before[1:], now[1:])) == 1   # the header gains human_written_fields; one data row changes
    assert read_csv(folder / "solutions.csv")[0]["purpose"] == "Say hello aloud, in a warm voice."
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []


def test_a_change_to_the_specifications_makes_the_page_out_of_date_not_edited(cfg):
    folder, after = beside(cfg)
    written(after)
    rowedit.set_fields(after, "speak-a-greeting", {"purpose": "A new purpose."})
    seen = sync.plans(after, registry.load(after))
    assert sum(p.human for p in seen) == 0
    lines = sync.problems_of(seen, after)
    assert lines and all("out of date" in line for line in lines)
    sync.sync(after, lambda: registry.load(after), "write", say=SAY)
    assert "A new purpose." in page_of(after, folder).read_text()
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []


def test_a_field_changed_on_both_sides_is_a_conflict_that_neither_side_loses(cfg):
    folder, after = beside(cfg)
    written(after)
    cell = read_csv(folder / "solutions.csv")[0]["purpose"]
    edit_page(after, folder, f"**Purpose:** {cell}", "**Purpose:** The page's text.")
    rowedit.set_fields(after, "speak-a-greeting", {"purpose": "The specifications' text."})
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    assert read_csv(folder / "solutions.csv")[0]["purpose"] == "The specifications' text."
    assert "The page's text." in page_of(after, folder).read_text()
    assert [c[:2] for p in sync.plans(after, registry.load(after)) for c in p.conflicts] == [("speak-a-greeting", "purpose")]
    sync.sync(after, lambda: registry.load(after), "apply", prefer="page", say=SAY)
    assert read_csv(folder / "solutions.csv")[0]["purpose"] == "The page's text."


def test_two_edits_to_two_fields_of_one_specification_both_survive(cfg):
    folder, after = beside(cfg)
    written(after)
    row = read_csv(folder / "solutions.csv")[0]
    edit_page(after, folder, f"**Purpose:** {row['purpose']}", "**Purpose:** Page purpose.")
    rowedit.set_fields(after, "speak-a-greeting", {"approach": "Specifications approach."})
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    now = read_csv(folder / "solutions.csv")[0]
    assert now["purpose"] == "Page purpose." and now["approach"] == "Specifications approach."


def test_a_new_section_becomes_a_record_with_an_id_and_its_solution_lists_a_new_implementation(cfg):
    folder, after = beside(cfg)
    written(after)
    path = page_of(after, folder)
    path.write_text(path.read_text().rstrip() + "\n\n### new\n\n**Name:** By sign language\n\n**Solution id:** speak-a-greeting\n\n**Description:** Hands only.\n", encoding="utf-8")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    assert "speak-a-greeting:by-sign-language" in [r["implementation_id"] for r in read_csv(folder / "implementations.csv")]
    assert "by-sign-language" in read_csv(folder / "solutions.csv")[0]["implementations"].split(";")
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []


def test_a_new_problem_section_gets_an_id_in_the_naming_form(cfg):
    folder, after = beside(cfg)
    written(after)
    edit_page(after, folder, "## Problems\n\n", "## Problems\n\n### new\n\n**Name:** Greeting is dull\n\n**Description:** Hellos lack warmth.\n\n")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    assert "prob-greeting-is-dull" in {r["problem_id"] for r in read_csv(folder / "problems.csv")}


def test_a_generated_line_is_never_read_as_an_edit_and_the_chosen_line_names_the_selection(cfg):
    folder, after = beside(cfg)
    written(after)
    text = page_of(after, folder).read_text()
    chosen = re.search(r"^> Chosen now: .*$", text, re.M)
    assert chosen and "By voice" in chosen.group(0) and "](#" in chosen.group(0)
    edit_page(after, folder, chosen.group(0), "> Chosen now: something a person typed here.")
    assert sum(p.human for p in sync.plans(after, registry.load(after))) == 0
    rowedit.set_fields(after, "speak-a-greeting", {"selected": ""})
    sync.sync(after, lambda: registry.load(after), "write", say=SAY)
    assert "> Chosen now: [By voice]" in page_of(after, folder).read_text()   # the only implementation is the chosen one without anyone saying so
    from esoi.structure.intent_registry.tables import read_header, write_csv
    path = folder / "implementations.csv"
    rows, cols = read_csv(path), read_header(path)
    write_csv(path, cols, rows + [dict(next(r for r in rows if r["solution_id"] == "speak-a-greeting"), implementation_id="speak-a-greeting:by-sign", name="By sign")])
    sync.sync(after, lambda: registry.load(after), "write", say=SAY)
    assert "No implementation is selected yet." in page_of(after, folder).read_text()


def mark_baseline(folder, implementation_id, reason="2026-12-14 kept only to measure against"):
    from esoi.structure.intent_registry.tables import read_header, write_csv
    path = folder / "implementations.csv"
    rows, cols = read_csv(path), read_header(path)
    for r in rows:
        if r["implementation_id"] == implementation_id:
            r["baseline"] = reason
    write_csv(path, cols + (["baseline"] if "baseline" not in cols else []), rows)


def set_cascade(cfg, metric_id, text):
    from esoi.structure.intent_registry.tables import read_header, write_csv
    path = cfg.structure / "metrics.csv"
    rows, cols = read_csv(path), read_header(path)
    for r in rows:
        if r["metric_id"] == metric_id:
            r["cascading_conditionals"] = text
    write_csv(path, cols, rows)


def set_results(cfg, rates):
    from esoi.structure.intent_registry.tables import read_header, write_csv
    rows, header = read_csv(cfg.results_path), read_header(cfg.results_path)
    for r in rows:
        passed = int(int(r["cases"]) * rates.get(r["impl"], 0))
        r.update(passed=str(passed), dev=f"{passed}/{r['cases']}")
    write_csv(cfg.results_path, header, rows)


def test_the_chosen_line_names_a_kept_incumbent_and_never_a_baseline_as_leader(cfg):
    from esoi.understanding.specification_correction import spec_page_chosen as chosen_module
    index = spec_page.Index(cfg, spec_page.collect(cfg))
    kept = chosen_module.Chosen(cfg.structure, "greet-a-person", "live", "it is the one selected and kept until measured at staged",
                                "shout", "staged", "kept")
    line = kept.line(index)
    assert "kept until measured at staged" in line and "shout" in line and "the metric's leader" not in line.lower()
    challenger = chosen_module.Chosen(cfg.structure, "greet-a-person", "live", "it is the one selected", "shout", "whole", "challenger")
    line = challenger.line(index)
    assert "shout" in line and "is a challenger at whole" in line and "the metric's leader" not in line.lower()


def test_the_chosen_line_names_a_rival_that_beats_the_selected_one_as_a_challenger_not_the_leader(cfg):
    set_cascade(cfg, "greeting-pass-rate", "whole [sample=full | real=no]")
    set_results(cfg, {"shout": 1, "live": 0})     # shout clearly beats the selected live
    written(cfg)
    text = page_of(cfg).read_text()
    chosen = re.search(r"^> Chosen now: .*$", text, re.M)
    assert chosen and "is a challenger" in chosen.group(0) and "the metric's leader is" not in chosen.group(0).lower()
    assert "whole" in chosen.group(0)


def test_a_baseline_implementation_is_listed_under_baselines_not_implementations(cfg):
    folder, after = beside(cfg)
    mark_baseline(folder, "speak-a-greeting:by-voice")
    written(after)
    text = page_of(after, folder).read_text()
    assert re.search(r"^## Baselines\s*$", text, re.M)
    base_at = re.search(r"^## Baselines\s*$", text, re.M).start()
    impl_at = re.search(r"^## Implementations\s*$", text, re.M)
    assert impl_at is None or impl_at.start() < base_at   # Baselines is a separate list, not merged into Implementations
    assert "### speak-a-greeting:by-voice" in text[base_at:]
    assert "### speak-a-greeting:by-voice" not in (text[impl_at.start():base_at] if impl_at else "")
    index = spec_page.Index(after, spec_page.collect(after))
    assert index.target(folder, "speak-a-greeting:by-voice") is not None   # still linkable
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []   # the page round-trips cleanly


def test_the_parser_takes_reflowed_text_other_bullets_and_a_blank_field(cfg):
    folder, after = beside(cfg)
    written(after)
    text = page_of(after, folder).read_text()
    block = re.search(r"\*\*Metric ids:\*\*\n(?:- .*\n)+", text).group(0)
    edit_page(after, folder, block, "**Metric ids:**\n* structure-coverage  \n")
    edit_page(after, folder, "**Purpose:**", "**Tags:**\n\n**Purpose:**")
    seen = sync.plans(after, registry.load(after))
    assert sum(p.human for p in seen) == 0 and not [c for p in seen for c in p.conflicts]


def test_an_unknown_field_name_is_reported_with_the_valid_ones(cfg):
    folder, after = beside(cfg)
    written(after)
    edit_page(after, folder, "**Purpose:**", "**Porpoise:**")
    seen = sync.plans(after, registry.load(after))
    assert any("Porpoise" in line and "Purpose" in line for p in seen for line in p.problems)


def test_show_and_edit_use_the_page_format(cfg, tmp_path):
    folder, after = beside(cfg)
    doc = tmp_path / "record.md"
    assert commands.show(after, "speak-a-greeting", str(doc), SAY) == 0
    assert doc.read_text().startswith("## Solutions") and "### speak-a-greeting" in doc.read_text()
    cell = read_csv(folder / "solutions.csv")[0]["purpose"]
    doc.write_text(doc.read_text().replace(f"**Purpose:** {cell}", "**Purpose:** Edited in the document."), encoding="utf-8")
    out = []
    assert commands.edit(after, "speak-a-greeting", str(doc), "", "person", lambda: [], out.append) == 0
    assert read_csv(folder / "solutions.csv")[0]["purpose"] == "Edited in the document."
    assert commands.set_field(after, "speak-a-greeting", "Out of scope", "Nothing else.", "", "person", lambda: [], out.append) == 0
    assert read_csv(folder / "solutions.csv")[0]["out_of_scope"] == "Nothing else."
    assert commands.set_field(after, "speak-a-greeting", "nonsense", "x", "", "person", lambda: [], out.append) == 2


def test_cells_of_several_lines_and_numbered_milestones_round_trip():
    for column, cell in (("knowledge", "2026-01-01: a. Because b.\n2026-02-01: c. Because d."),
                         ("milestones", "1. First [met: 2026-01-01] 2. Second one 3. Third"),
                         ("cascading_conditionals", "free [a=1 | b=2] > one [c=3 > d]"),
                         ("description", "- starts like a bullet"), ("name", "plain text")):
        lines = rf.render_lines(column, cell, "id", "s", lambda token, solution: None, {})
        again = rf.parse_lines(column, "id", lines[0], lines[1:])
        assert again == cell, (column, lines)


def test_a_single_conditional_shows_its_instruction_rating_pass_and_condition():
    """A cascade of one conditional is displayed as a list item with its text fields under it, and reads back as the same cell and fields."""
    cell = "idea [kind=idea | scale=metric-fit | tier=1]"
    edges = {"instruction": {"idea": "The owner rates it."}, "rating": {"idea": "0 means no; 1 means yes."},
             "pass": {"idea": "At least 0.67."}, "when": {"idea": "When it changes."}}
    lines = rf.render_lines("cascading_conditionals", cell, "id", "s", lambda token, solution: None, {}, edges)
    assert lines[:2] == ["", f"- {cell}"]
    for label, field in (("Instruction", "instruction"), ("Rating", "rating"), ("Pass", "pass"), ("When", "when")):
        assert f"  - **{label}:** {edges[field]['idea']}" in lines
    assert rf.parse_lines("cascading_conditionals", "id", lines[0], lines[1:]) == cell
    assert rf.parse_edges(lines[1:], rf.stage_name) == edges
    assert rf.render_lines("cascading_conditionals", cell, "id", "s", lambda token, solution: None, {}) == [cell]


def test_every_link_of_every_page_of_this_repository_resolves():
    """The library's own pages (generated by `esoi check --write-docs`): each relative link names a file that exists and a heading it has."""
    root = Path(__file__).resolve().parents[3]
    pages = [p for p in root.rglob(spec_page.PAGE) if "build" not in p.parts and ".git" not in p.parts]
    if not (root / "esoi.toml").is_file() or not pages:
        return
    checked = 0
    for page in pages:
        for target in re.findall(r"\]\(([^)\s]*)\)", page.read_text(encoding="utf-8")):
            if target.startswith(("http:", "https:")):
                continue
            path, _, anchor = target.partition("#")
            dest = (page.parent / path).resolve() if path else page
            assert dest.exists(), f"{page.relative_to(root)}: {target}"   # an artifact may be a folder
            if anchor and dest.suffix == ".md":
                assert anchor in anchors_of(dest.read_text(encoding="utf-8")), f"{page.relative_to(root)}: {target}"
            checked += 1
    assert checked > 500


def test_a_record_that_moved_or_was_removed_leaves_the_page_out_of_date_and_not_edited(cfg):
    folder, after = beside(cfg)
    written(after)
    rowedit.remove_row(folder, "problems.csv", "problem_id", "speak-a-greeting-needs-saying")
    seen = sync.plans(after, registry.load(after))
    assert not [line for p in seen for line in p.problems] and sum(p.human for p in seen) == 0
    assert any(p.stale for p in seen)


def edge_solution(cfg, folder):
    """Give the solution of the beside-code folder a second metric link, so an edge field has two ids to tell apart."""
    row = read_csv(folder / "solutions.csv")[0]
    return row, row["metric_ids"].split(";")[0]


def test_edge_fields_are_read_from_the_template_and_stored_as_json_beside_the_link(cfg):
    from esoi.structure.intent_registry import edges
    from esoi.structure.intent_registry.template_sync.template import load_for
    found = edges.edge_fields(load_for(cfg), "solution")
    assert set(edges.columns_of(load_for(cfg), "solution")) == {"metric_ids_limitations", "ideal_ids_limitations"}      # the reason of an applied solution is a column of its own row
    assert set(found) == {"metric_ids", "ideal_ids"} and [n for n, q in found["metric_ids"]] == ["limitations"]
    assert "measures of success" in found["metric_ids"][0][1] and "scope of measurement" in found["ideal_ids"][0][1]
    assert edges.split_column("metric_ids_limitations") == ("metric_ids", "limitations") and edges.split_column("metric_ids") is None
    assert edges.write({"b": "x", "a": " y "}, ["a", "b"]) == '{"a": "y", "b": "x"}' and edges.write({"a": " "}, ["a"]) == ""
    assert edges.read('{"a": "y"}') == {"a": "y"}


def test_an_edge_field_is_shown_under_its_link_edited_on_the_page_and_stored_in_link_order(cfg):
    folder, after = beside(cfg)
    row, metric = edge_solution(after, folder)
    rowedit.set_fields(after, "speak-a-greeting", {"metric_ids_limitations": '{"%s": "It cannot see tone."}' % metric})
    written(after)
    text = page_of(after, folder).read_text()
    assert f"- [{metric}]" in text and "  - **Limitations:** It cannot see tone." in text
    assert "Metric ids limitations" not in text   # never a field of its own on the page
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []
    edit_page(after, folder, "  - **Limitations:** It cannot see tone.", "  - **Limitations:** It cannot see\n    tone, nor the room.")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    assert read_csv(folder / "solutions.csv")[0]["metric_ids_limitations"] == '{"%s": "It cannot see tone, nor the room."}' % metric
    edit_page(after, folder, "  - **Limitations:** It cannot see tone, nor the room.\n", "")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    assert read_csv(folder / "solutions.csv")[0]["metric_ids_limitations"] == ""


def test_an_edge_field_can_be_added_on_a_page_to_a_file_without_the_column(cfg):
    folder, after = beside(cfg)
    row, metric = edge_solution(after, folder)
    assert "metric_ids_limitations" not in read_csv(folder / "solutions.csv")[0]
    written(after)
    edit_page(after, folder, f"- [{metric}]", f"- [{metric}]", )
    path = page_of(after, folder)
    text = path.read_text()
    line = next(l for l in text.splitlines() if l.startswith(f"- [{metric}]"))
    path.write_text(text.replace(line, line + "\n  - **Limitations:** Added on the page.", 1))
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    assert read_csv(folder / "solutions.csv")[0]["metric_ids_limitations"] == '{"%s": "Added on the page."}' % metric


def test_an_edge_text_for_an_id_the_link_does_not_hold_is_a_finding(cfg):
    folder, after = beside(cfg)
    rowedit.set_fields(after, "speak-a-greeting", {"metric_ids_limitations": '{"nobody": "x"}'})
    from esoi.structure.commands import intent_tree_problems
    assert any("metric_ids_limitations has text for 'nobody'" in line for line in intent_tree_problems(config_of(after)))


def config_of(cfg):
    from esoi.structure.intent_registry import config
    return config.load(cfg.root)


def knowledge_repo(cfg):
    """A beside-code solution with two knowledge rows listed in its knowledge cell."""
    from esoi.structure.intent_registry import tables
    folder, after = beside(cfg)
    columns = ["knowledge_id", "claim", "kind", "source", "solution_ids", "status", "status_by", "recorded", "expiration", "investigation_id"]
    tables.write_csv(folder / "knowledge.csv", columns, [
        {"knowledge_id": "k-speak-1", "claim": "People answer a spoken greeting faster than a written one.", "kind": "evidence", "source": "A usability study, 2019 (small)", "solution_ids": "speak-a-greeting", "status": "active"},
        {"knowledge_id": "k-speak-2", "claim": "A greeting should be warm.", "kind": "assumption", "source": "Chosen by the owner", "solution_ids": "speak-a-greeting", "status": "active"}])
    rowedit.set_fields(after, "speak-a-greeting", {"knowledge": "knowledge.csv: k-speak-1;k-speak-2"})
    return folder, after


def test_knowledge_is_a_short_list_with_a_compact_tail_and_edits_reach_knowledge_csv(cfg):
    folder, after = knowledge_repo(cfg)
    written(after)
    text = page_of(after, folder).read_text()
    assert "- People answer a spoken greeting faster than a written one. *(evidence, not checked; A usability study, 2019 (small))* <!-- k-speak-1 -->" in text
    assert "knowledge.csv:" not in text.split("**Knowledge:**")[1].split("**")[0]
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []
    path = page_of(after, folder)
    path.write_text(text.replace("A greeting should be warm.", "A greeting should sound warm.")
                    .replace("*(assumption; Chosen by the owner)*", "*(perspective; Chosen by the owner)*")
                    .replace("- A greeting should sound warm.", "- A new thought, written on the page. *(theory; Somebody, 2020)*\n- A greeting should sound warm."), encoding="utf-8")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    rows = {r["knowledge_id"]: r for r in read_csv(folder / "knowledge.csv")}
    assert rows["k-speak-2"]["claim"] == "A greeting should sound warm." and rows["k-speak-2"]["kind"] == "perspective"
    assert rows["k-speak-a-greeting-1"]["claim"] == "A new thought, written on the page." and rows["k-speak-a-greeting-1"]["kind"] == "theory" and rows["k-speak-a-greeting-1"]["solution_ids"] == "speak-a-greeting"
    assert read_csv(folder / "solutions.csv")[0]["knowledge"] == "knowledge.csv: k-speak-1;k-speak-a-greeting-1;k-speak-2"
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []


def test_a_knowledge_item_taken_off_the_page_is_unlinked_not_deleted(cfg):
    folder, after = knowledge_repo(cfg)
    written(after)
    path = page_of(after, folder)
    lines = [l for l in path.read_text().splitlines() if "k-speak-1" not in l]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    rows = {r["knowledge_id"]: r for r in read_csv(folder / "knowledge.csv")}
    assert rows["k-speak-1"]["solution_ids"] == "" and read_csv(folder / "solutions.csv")[0]["knowledge"] == "knowledge.csv: k-speak-2"


def test_a_field_a_person_wrote_carries_the_human_marker_and_the_marker_is_never_an_edit(cfg):
    folder, after = beside(cfg)
    written(after)
    assert f" {rf.HUMAN_MARK}**" not in page_of(after, folder).read_text(encoding="utf-8")
    cell = read_csv(folder / "solutions.csv")[0]["purpose"]
    edit_page(after, folder, f"**Purpose:** {cell}", "**Purpose:** Say hello.")
    sync.sync(after, lambda: registry.load(after), "apply", say=SAY)
    assert read_csv(folder / "solutions.csv")[0]["human_written_fields"] == "purpose"
    text = page_of(after, folder).read_text(encoding="utf-8")
    assert "**Purpose [human]:** Say hello." in text and text.count(f" {rf.HUMAN_MARK}:**") == 1
    assert "Human written fields" not in text   # the column is metadata, not a field of the page
    assert sync.problems_of(sync.plans(after, registry.load(after)), after) == []   # reading the marked page back finds no edit
    edit_page(after, folder, "**Purpose [human]:** Say hello.", "**Purpose:** Say hello.")   # removing the marker by hand is no edit either
    assert sum(p.human for p in sync.plans(after, registry.load(after))) == 0
    shown = commands.document(after, "speak-a-greeting")
    assert "**Purpose [human]:** Say hello." in shown


def test_an_ai_apply_over_a_persons_field_is_refused_unless_replace_human(cfg):
    folder, after = beside(cfg)
    rowedit.set_fields(after, "speak-a-greeting", {"purpose": "A person wrote this."}, by="person")
    written(after)
    edit_page(after, folder, "**Purpose [human]:** A person wrote this.", "**Purpose [human]:** An AI rewrote it.")
    sync.sync(after, lambda: registry.load(after), "apply", by="ai", say=SAY)
    assert read_csv(folder / "solutions.csv")[0]["purpose"] == "A person wrote this."
    sync.sync(after, lambda: registry.load(after), "apply", by="ai", say=SAY, replace_human=True)
    row = read_csv(folder / "solutions.csv")[0]
    assert row["purpose"] == "An AI rewrote it." and "purpose" not in row["human_written_fields"].split(";")
