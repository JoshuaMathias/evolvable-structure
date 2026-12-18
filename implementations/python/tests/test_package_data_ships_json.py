"""Every JSON data file under esoi/ must be shipped in the wheel (v0.18.0 left author_framework.json out and Apply philosophy
raised FileNotFoundError in production). The package-data globs in pyproject.toml must match each one."""
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_every_json_file_matches_a_package_data_glob():
    globs = tomllib.loads((ROOT / "pyproject.toml").read_text())["tool"]["setuptools"]["package-data"]["esoi"]
    package = ROOT / "esoi"
    missing = [str(p.relative_to(package)) for p in package.rglob("*.json")
               if "__pycache__" not in p.parts and not any(p.relative_to(package).match(g) for g in globs)]
    assert not missing, f"JSON files not shipped in the wheel: {missing}"
