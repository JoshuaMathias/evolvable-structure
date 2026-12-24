"""The README of an intent or solution folder: bold names that link to the full specification, the solution block (purpose, selected implementation,
metric with formula, measuring solutions), no second copy of the specifications, dependencies as links, and every relative link real."""
import re
from pathlib import Path

from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.structure.intent_registry import config, registry, tables
from esoi.understanding.readable_specs import readme, readme_view
from esoi.understanding.specification_correction import spec_page, spec_page_sync
from test_intents import rewrite
from test_readme_hierarchy import hierarchy

LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")


def github_slug(text):
    return spec_page.slug(re.sub(r"[`*]|\[([^\]]*)\]\([^)]*\)", r"\1", text.strip()))


def anchors_of(path):
    """The heading ids of a markdown file as GitHub numbers them (a repeated heading text gets -1, -2)."""
    seen, out = {}, set()
    inside = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            inside = not inside
        found = None if inside else re.match(r"#{1,6}\s+(.*?)\s*#*$", line)
        if found:
            base = github_slug(found.group(1))
            out.add(base if base not in seen else f"{base}-{seen[base]}")
            seen[base] = seen.get(base, 0) + 1
    return out


def written(cfg, loaded):
    """Write every README and SPECS page of the fixture project (a temporary directory) and return their paths."""
    out = []
    for path, text in readme.pages(cfg, loaded):
        path.write_text(text, encoding="utf-8")
        out.append(path)
    _, specs = spec_page_sync.expected_pages(cfg, loaded)
    for folder, text in specs.items():
        (folder / "SPECS.md").write_text(text, encoding="utf-8")
        out.append(folder / "SPECS.md")
    return out


def broken_links(paths):
    bad = []
    for path in paths:
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            if "://" in target or target.startswith(("mailto:", "#")) and not target[1:]:
                continue
            file_part, _, anchor = target.partition("#")
            found = (path.parent / file_part).resolve() if file_part else path
            if not found.exists():
                bad.append((path.name, target, "no such file"))
            elif anchor and found.suffix == ".md" and anchor not in anchors_of(found):
                bad.append((path.name, target, "no such heading"))
    return bad


def metric_setup(cfg):
    """The fixture with one metric's formula emptied (so its legacy record shows) and a parameter set on another."""
    def edit(rows, cols):
        cols += [c for c in ("record", "parameters") if c not in cols]
        for r in rows:
            coverage = r["metric_id"] == "structure-coverage"
            r.update(formula="" if coverage else r["formula"], record="Share of solutions with a recorded run." if coverage else "",
                     parameters='{"measure-greeting-pass-rate": "Two cases: Ada and Bo."}' if r["metric_id"] == "greeting-pass-rate" else "")
    rewrite(cfg.structure / "metrics.csv", edit)


def page(cfg):
    loaded = registry.load(cfg)
    view = readme_view.view_of(cfg, loaded)
    return readme.render(loaded, view.intents[0], view, "glance")


def block_of(text, heading):
    return text.split(heading, 1)[1].split("\n### ", 1)[0]


def test_every_name_before_a_one_liner_is_bold_and_a_link_to_its_full_specification(cfg):
    text = page(cfg)
    assert "- **[Greetings written by hand](SPECS.md#greeting-by-hand):** People are greeted by hand" in text
    assert "- **[Consistent greeting](SPECS.md#consistent-greeting):** Every person is greeted" in text
    block = block_of(text, "### [Greet a person](SPECS.md#greet-a-person) ([`greet-a-person`](SPECS.md#greet-a-person))")
    assert re.search(r"Selected implementation:\*\* \*\*\[Package function\]\(SPECS\.md#[^)]+\):\*\* Formats the name", block)
    assert re.search(r"- \*\*Metric:\*\* \*\*\[Greeting pass rate\]\(SPECS\.md#[^)]+\):\*\* Ensure the greeting", block)


def test_a_solution_block_runs_purpose_then_selected_implementation_then_metric_with_formula_then_measuring_solutions(cfg):
    metric_setup(cfg)
    block = block_of(page(cfg), "### [Greet a person]")
    order = [block.index(part) for part in ("**Purpose:**", "- **Selected implementation:**", "- **Metric:**", "  - **Formula:**", "  - **Measured by:**", "#### Top implementations of")]
    assert order == sorted(order)
    assert "  - **Formula:** [(Greeting pass rate, 1)]" in block
    assert re.search(r"    - \*\*\[Greeting pass rate\]\(SPECS\.md#measure-greeting-pass-rate\):\*\* Ensure the greeting keeps the name", block)
    assert "      - **Parameters:** Two cases: Ada and Bo." in block


def test_the_formula_falls_back_to_the_legacy_record_and_is_never_blank(cfg):
    metric_setup(cfg)
    text = page(cfg)
    assert "  - **Formula:** Share of solutions with a recorded run." in text
    rewrite(cfg.structure / "metrics.csv", lambda rows, cols: [r.update(formula="", record="") for r in rows])
    assert "  - **Formula:** No formula is written yet" in page(cfg)
    assert "Formula:** \n" not in page(cfg) and "Formula:**\n" not in page(cfg)


def test_a_metric_that_is_itself_a_solution_still_shows_its_purpose(cfg):
    rewrite(cfg.structure / "solutions.csv", lambda rows, cols: [r.update(purpose="Ensure every greeting keeps the name and its form, so no person is greeted wrongly.")
                                                                 for r in rows if r["solution_id"] == "measure-greeting-pass-rate"])
    block = block_of(page(cfg), "### [Greet a person]")
    assert "    - **[Greeting pass rate]" in block and "Ensure every greeting keeps the name and its form, so no person is greeted wrongly." in block


def test_a_measuring_solution_with_a_purpose_shows_it_beside_its_linked_name(cfg):
    block = block_of(page(cfg), "### [Greet a person]")
    measured = block.split("  - **Measured by:**\n", 1)[1].splitlines()[0]
    assert measured.startswith("    - **[") and "](SPECS.md#" in measured and ":** " in measured


def test_the_page_has_no_second_copy_of_the_specifications_below_a_divider(cfg):
    text = page(cfg)
    assert "\n---\n" not in text and "## The full specifications" not in text
    assert text.count("## Problems") == 1 and "### Problems" not in text and "### Ideals" not in text and "### Metrics" not in text


def test_an_implementations_dependencies_are_links_in_the_readme_list_and_in_the_specifications_page(cfg):
    loaded = registry.load(cfg)
    view = readme_view.view_of(cfg, loaded)
    block = block_of(page(cfg), "### [Greetings sent]")
    assert "- **Uses:** [Greet a person](SPECS.md#greet-a-person), [Check the project structure](SPECS.md#project-structure)" in block
    _, specs = spec_page_sync.expected_pages(cfg, loaded)
    spec = specs[cfg.structure]
    section = spec.split("### project-purpose:the-project", 1)[1].split("\n### ", 1)[0]
    assert "[greet-a-person](#greet-a-person)" in section and "[project-structure](#project-structure)" in section


def test_a_folder_readme_lists_its_implementations_with_what_each_depends_on_as_links(cfg):
    after, loaded, pages, root_leaf, voices, leaf = hierarchy(cfg)
    def edit(rows, cols):
        cols += [c for c in ("uses_solution_ids",) if c not in cols]
        for r in rows:
            r["uses_solution_ids"] = "greet-loudly"
    rewrite(leaf / "implementations.csv", edit)
    after = config.load(cfg.root)
    pages = dict(readme.pages(after, registry.load(after)))
    table = pages[leaf / "README.md"].split("## Implementations\n", 1)[1].split("\n## ", 1)[0]
    assert "| Depends on |" in table and "[Greet loudly](../../README.md)" not in table
    assert re.search(r"\| \[[^\]]+\]\([^)]*greeter/README\.md\) \|", table)
    assert "| none |" not in table


def test_every_relative_link_of_every_generated_page_reaches_a_file_and_a_heading_that_exist(cfg):
    metric_setup(cfg)
    from test_intents import add_sub_intent
    add_sub_intent(cfg)
    (cfg.root / "README.md").write_text("# project\n")
    paths = written(cfg, registry.load(cfg))
    assert any(p.name == "SPECS.md" for p in paths)
    assert sum(len([t for t in LINK.findall(p.read_text()) if "SPECS.md#" in t]) for p in paths if p.name == "README.md") > 15   # the check has links to check
    assert broken_links(paths) == []


def test_every_relative_link_of_a_hierarchy_with_solution_folders_is_real(cfg):
    after, loaded, pages, root_leaf, voices, leaf = hierarchy(cfg)
    paths = written(after, loaded)
    assert {p.parent for p in paths if p.name == "README.md"} >= {leaf, voices, root_leaf}
    assert broken_links(paths) == []


def test_the_link_check_catches_a_missing_heading_and_a_missing_file(tmp_path):
    (tmp_path / "SPECS.md").write_text("# Specs\n\n## Problems\n\n### one\n")
    (tmp_path / "README.md").write_text("[a](SPECS.md#one) [b](SPECS.md#two) [c](gone.md)\n")
    assert [b[1] for b in broken_links([tmp_path / "README.md"])] == ["SPECS.md#two", "gone.md"]
