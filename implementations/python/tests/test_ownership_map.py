"""ownership-map lists the parts that exist for each solution, from the components table."""
from esoi.structure.ownership_map import interface

COMPONENTS = [{"component_id": "docs", "solutions": "the-standard;the-steps"}, {"component_id": "code", "solutions": "the-standard"},
              {"component_id": "idle", "solutions": "no-files"}]


def test_each_part_is_listed_under_every_solution_of_every_component_that_owns_it():
    owners = {"docs/a.md": ["docs"], "src/x.py": ["code"], "src/y.py": ["code", "docs"], "stray.txt": []}
    assert interface.parts_by_solution(owners, COMPONENTS) == {
        "no-files": [], "the-standard": ["docs/a.md", "src/x.py", "src/y.py"], "the-steps": ["docs/a.md", "src/y.py"]}


def test_a_part_no_component_owns_is_under_no_solution():
    assert "stray.txt" not in sum(interface.parts_by_solution({"stray.txt": []}, COMPONENTS).values(), [])


def test_the_arm_answers_for_a_project(tmp_path):
    from esoi.understanding.the_standard import scaffold
    scaffold.init(tmp_path, package="demo", say=lambda text: None)
    found = interface.ComponentRows().by_solution(str(tmp_path))
    assert isinstance(found, dict) and all(isinstance(files, list) for files in found.values())
    assert isinstance(interface.OwnershipMapping, type) and isinstance(interface.ComponentRows(), interface.OwnershipMapping)
