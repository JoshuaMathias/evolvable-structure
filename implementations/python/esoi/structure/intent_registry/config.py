"""One configuration per adopting repository: ``esoi.toml`` (top-level keys) or ``[tool.esoi]`` in ``pyproject.toml``.

Every key has a default, so a repository states only what differs. Paths are relative to the folder that holds
the config file (the repository root). Sub-tables (``[rules.S13]``, ``[hermetic]``, ``[consumer]``, ``[parent]``, ``[sheets]``, ``[skill]``, ``[records]``, ``[evidence]``, ``[consider]``)
are kept as plain dicts for the module that reads them.

    package = "mylib"                 # the importable package the module rules look at ("" turns them off)
    layers = ["core", "adapters", ["cli", "tools"]]   # inner to outer; a nested list shares one rank
    disable = ["S13"]                 # rule ids that do not apply here
    plugins = ["tools/my_rules.py"]   # extra rules (see esoi.structure.structure_check.rules)
"""
from __future__ import annotations

import copy
import json
import os
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple, get_args, get_origin, get_type_hints

from esoi.terminal_text import plural
from esoi.structure.intent_registry.setting_names import nearest, unknown_settings
from esoi.structure.intent_registry.tables import DEFAULT_METRIC_COMMAND

CONFIG_NAME = "esoi.toml"
TEMPLATE_ENV = "ESOI_TEMPLATE_SOURCE"
DEFAULT_OTHER_LAYERS = ["docs", "evaluation", "examples", "scripts", "tests", "vendor", "prompts"]
# The folder that holds a project's top intent. One place, so renaming the default is one edit. The folder only HOLDS the
# top intent (its intent.csv and its specifications): the top intent itself is the project's own purpose, why the project
# exists, whatever the folder is called.
DEFAULT_STRUCTURE_DIR = "esoi"
# Folders earlier versions used by default, in the order they are looked for when `structure_dir` is not configured.
PREVIOUS_STRUCTURE_DIRS = ("structure", "docs/structure")
SPECIFICATION_FILES = ("intent.csv", "solutions.csv", "problems.csv")


NOTED: Set[Path] = set()   # roots whose fallback note was printed, so a run says it once


STALENESS_RULES = ("repo_wide", "component_paths", "import_closure")


class ConfigError(ValueError):
    """The configuration is missing or malformed."""


class ConfigMissing(ConfigError):
    """There is no configuration file at all (a malformed one is a plain ConfigError)."""


@dataclass
class Config:
    """The resolved configuration of one repository."""
    root: Path
    package: str = ""
    package_dir: str = ""
    layers: List[Any] = field(default_factory=list)
    other_layers: List[str] = field(default_factory=lambda: list(DEFAULT_OTHER_LAYERS))
    max_lines: int = 1500
    root_python_files: bool = False
    root_python_allow: List[str] = field(default_factory=list)
    docstring_exempt: List[str] = field(default_factory=lambda: ["/vendor/"])
    structure_dir: str = DEFAULT_STRUCTURE_DIR
    tracker_folder: str = "tracker"   # the generated review tracker, a folder inside structure_dir (never an intent)
    evaluation_dir: str = "evaluation/components"
    results: str = ""
    shared_eval_dirs: List[str] = field(default_factory=lambda: ["__pycache__"])
    code_paths: List[str] = field(default_factory=list)
    metric_command: str = DEFAULT_METRIC_COMMAND
    live_imports: List[str] = field(default_factory=list)
    live_calls: List[str] = field(default_factory=list)
    paid_arms: List[str] = field(default_factory=list)
    staleness_rule: str = ""   # "repo_wide", "component_paths" or "import_closure": what a recorded result measures (esoi.optimization.when_metrics_are_run.know_what_a_result_measures.staleness); blank: the specifications' selected arm, else the library default
    prices: Dict[str, Dict[str, float]] = field(default_factory=dict)
    balance: Dict[str, Dict[str, Any]] = field(default_factory=dict)   # per component: weights and budgets of the balanced score (esoi.optimization.measurement_harness.balance)
    structure_note: str = field(default="", init=False, repr=False)   # set when the folder fell back to a previous default
    selection: Any = ""   # a selection table "path.py:ATTR", or a [selection] table of deployment choices (see selection_table)
    selection_env: Dict[str, Any] = field(default_factory=dict)   # older environment variables per solution id: "VAR" or ["VAR", ...]
    overall: str = ""
    python_path: List[str] = field(default_factory=list)
    cache: bool = True
    templates_dir: str = ""
    excerpts_file: str = ""
    tracker_extra: Dict[str, List[str]] = field(default_factory=dict)
    template_source: str = ""
    template_csv: str = ""
    version_stamp: str = ""   # the generated stamp of the skill and template this library follows (esoi.structure.intent_registry.template_sync.versioning); only a library sets it
    plugins: List[str] = field(default_factory=list)
    disable: List[str] = field(default_factory=list)
    rules: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    hermetic: Dict[str, Any] = field(default_factory=dict)
    consumer: Dict[str, Any] = field(default_factory=dict)
    sheets: Dict[str, Any] = field(default_factory=dict)
    examples: Dict[str, Any] = field(default_factory=dict)   # [examples] page = "docs/...md" and records = [ids]: the worked examples the field-examples page quotes (esoi.understanding.readable_specs.field_examples)
    remote: Dict[str, Any] = field(default_factory=dict)   # [remote] adapter = "module:factory", state_file, [remote.options]: the system that holds a remote copy of an intent's specifications (esoi.understanding.remote_copy_sync.remote_adapter)
    hygiene: Dict[str, Any] = field(default_factory=dict)
    docs: Dict[str, Any] = field(default_factory=dict)   # [docs] wiki_extra: pages outside docs/ the generated wiki carries
    skill: Dict[str, Any] = field(default_factory=dict)
    parent: Dict[str, Any] = field(default_factory=dict)   # [parent] records = "../hub" or snapshot = "..json": the package this one builds on (rule S35)
    records: Dict[str, Any] = field(default_factory=dict)   # [records] approved_fields: columns the specification's owner approved; operator_types: kinds of operator the project adds
    switching: Dict[str, Any] = field(default_factory=dict)   # [switching] and [switching.<solution id>]: stricter requirements for switching (esoi.optimization.leaderboard.switching_policy.policy_for)
    tier_one: Dict[str, Any] = field(default_factory=dict)   # [tier_one] verifier = "module:function": who may vouch for a person's tier 1 rating (esoi.optimization.leaderboard.tier_one)
    tests: Dict[str, Any] = field(default_factory=dict)   # [tests] choose = false turns it off, seconds = 600: whoever starts all tests gets the ones that matter now (esoi.structure.intent_registry.review_the_impact_of_a_change.pytest_hook)
    expiration: Dict[str, Any] = field(default_factory=dict)   # [expiration] default = "90 days": when results expire unless a metric or stage says otherwise (esoi.optimization.leaderboard.cascade_stages.load_stages)
    evidence: Dict[str, Any] = field(default_factory=dict)   # [evidence] file = "path.csv", [evidence.aliases] candidate = "implementation" and [evidence.agreement] source = "..." with kind = [agreed, compared] (the weight of each source kind) (esoi.optimization.when_metrics_are_run.public_evidence.evidence_records)
    readme: Dict[str, Any] = field(default_factory=dict)   # [readme] layout = "glance" | "full" | "links": the README layout (esoi.understanding.readable_specs.readme)
    harness: Dict[str, Any] = field(default_factory=dict)   # [harness] cassette = "dir": record and replay model calls (esoi.optimization.measurement_harness.resource_metering.cassette); off by default
    builds_on: Dict[str, Any] = field(default_factory=dict)   # [builds_on.<component>.<name>] repo, component, share, on_stale: metrics this one builds on (esoi.optimization.when_metrics_are_run.know_what_a_result_measures.builds_on)
    consider: Dict[str, Any] = field(default_factory=dict)   # [consider] budget and [[consider.records]] files of findings and candidates that join a solution's prompt (esoi.understanding.solution_consideration.network_specs)
    philosophy: Dict[str, Any] = field(default_factory=dict)   # [philosophy] assumptions = "path.json" or ".toml": the project's own assumptions, layered over the author's framework (esoi.runtime.implementation_selection.call_context)
    adopts: Dict[str, Any] = field(default_factory=dict)   # [adopts.<library>] repo, url: libraries whose solutions this repository adopts (esoi.structure.library_adoption.resolve)
    session: Dict[str, Any] = field(default_factory=dict)   # [session] order = ["due", "stops work"]: what comes first of what waits for the owner (esoi.ui.share_a_session.needs)
    source: Optional[Path] = None

    def __post_init__(self) -> None:
        self.root = Path(self.root).resolve()
        self.package_dir = self.package_dir or self.package
        self.results = self.results or f"{self.evaluation_dir}/results.csv"
        self.code_paths = self.code_paths or ([self.package_dir] if self.package_dir else [])
        self.live_imports = self.live_imports or ([self.package] if self.package else [])
        if self.staleness_rule and self.staleness_rule not in STALENESS_RULES:
            raise ConfigError(f"staleness_rule must be one of {', '.join(STALENESS_RULES)}, not {self.staleness_rule!r}")
        names = self.layer_names
        if len(set(names)) != len(names):
            raise ConfigError("layers lists a layer twice")
        asked = self.switching if isinstance(self.switching, dict) else {}
        for name, one in [("switching", asked), *((f"switching.{name}", one) for name, one in asked.items() if isinstance(one, dict))]:
            alpha, least = one.get("alpha", 0.05), one.get("min_cases", 0)
            if not isinstance(alpha, (int, float)) or not 0 < alpha <= 0.05 or not isinstance(least, int) or least < 0:
                raise ConfigError(f"[{name}] has alpha = {alpha!r} and min_cases = {least!r}: alpha is above 0 and at most 0.05, and min_cases is a whole number from 0. A project can ask for more than ESOI does, not for less")
        held = self.selection.get("holdout", 0) if isinstance(self.selection, dict) else 0
        if not isinstance(held, (int, float)) or not 0 <= held < 1:
            raise ConfigError(f"[selection] holdout is {held!r}: write the share of the cases to keep out of the choice, from 0 to below 1, such as 0.2")

    @property
    def operator_types(self) -> List[str]:
        """The kinds of operator this project adds to the template's: ``operator_types = ["community"]`` under ``[records]``."""
        found = self.records.get("operator_types", []) if isinstance(self.records, dict) else []
        return [found] if isinstance(found, str) else [str(one) for one in found]

    @property
    def approved_fields(self) -> Dict[str, Set[str]]:
        """Columns of each specification file that the owner of the specification approved beyond the template, from
        ``[records.approved_fields]`` (``solutions = ["column", ...]``; a key may also be written ``solutions.csv``)."""
        table = self.records.get("approved_fields", {}) if isinstance(self.records, dict) else {}
        out: Dict[str, Set[str]] = {}
        for name, columns in table.items():
            out[name if name.endswith(".csv") else f"{name}.csv"] = {str(c) for c in columns}
        return out

    @property
    def selection_table(self) -> str:
        """The legacy selection table named by ``selection = "path.py:ATTR"``, or by ``table = "..."`` inside a
        ``[selection]`` table; empty when the repository has none."""
        return self.selection if isinstance(self.selection, str) else str(self.selection.get("table", ""))

    @property
    def selection_choices(self) -> Dict[str, str]:
        """The deployment layer of the selection cascade: ``[selection]`` entries ``solution_id = "implementation"``."""
        if isinstance(self.selection, str):
            return {}
        return {str(k): str(v) for k, v in self.selection.items() if k not in ("table", "holdout")}

    @property
    def has_code(self) -> bool:
        """Whether the project is software (it names a package or the paths of its code). One that is not is never told about code."""
        return bool(self.package or self.package_dir or self.code_paths)

    @property
    def structure(self) -> Path:
        return self.root / self.structure_dir

    @property
    def intent_mode(self) -> bool:
        """Whether the configured folder holds a top intent (an ``intent.csv``) rather than the legacy layout."""
        return (self.structure / "intent.csv").is_file()

    @property
    def evaluation(self) -> Path:
        return self.root / self.evaluation_dir

    @property
    def results_path(self) -> Path:
        return self.root / self.results

    @property
    def per_case(self) -> str:
        """The per-case log written beside the results log when a component has circumstances (``esoi.optimization.measurement_harness.record_slices.record_slices``)."""
        return str(Path(self.results).with_name("per_case.csv"))

    @property
    def runs_log(self) -> str:
        """The log of every run, finished or stopped, beside the results log (``esoi.optimization.when_metrics_are_run.run_log``). The leaderboard never reads it."""
        return str(Path(self.results).with_name("runs.csv"))

    @property
    def written_by_runs(self) -> Tuple[str, ...]:
        """The files ESOI itself keeps of results beside the results log. They are never measured code: writing one changes no result."""
        return (self.results, self.per_case, self.runs_log, str(Path(self.results).with_name("attestations.csv")))

    @property
    def tracker_dir(self) -> Path:
        return self.structure / self.tracker_folder

    @property
    def layer_names(self) -> List[str]:
        """Every layer name; an entry of ``layers`` may be a list of names that share one rank."""
        return [n for entry in self.layers for n in ([entry] if isinstance(entry, str) else entry)]

    @property
    def layer_rank(self) -> Dict[str, int]:
        ranks: Dict[str, int] = {}
        for index, entry in enumerate(self.layers):
            for name in ([entry] if isinstance(entry, str) else entry):
                ranks[name] = index
        return ranks

    @property
    def component_layers(self) -> set:
        return set(self.layer_names or ["core"]) | set(self.other_layers)   # a project that orders no layers has one, `core`: its code

    def module_path(self, module: str) -> str:
        """The repository-relative file of a dotted module name inside the package (``pkg.a.b`` -> ``pkg/a/b.py``)."""
        if self.package and (module == self.package or module.startswith(self.package + ".")):
            module = self.package_dir.replace("/", ".") + module[len(self.package):]
        return module.replace(".", "/") + ".py"

    def option(self, rule: str, key: str, default: Any = None) -> Any:
        """A per-rule option from ``[rules.<id>]``."""
        return self.rules.get(rule, {}).get(key, default)

    def is_disabled(self, rule: str) -> bool:
        return rule in self.disable

    def enabled(self, rule: str) -> bool:
        """Whether an opt-in rule runs: ``[rules.<id>] enabled = true`` and not listed in ``disable``."""
        return bool(self.option(rule, "enabled", False)) and not self.is_disabled(rule)

    def template_source_path(self, override: Optional[str] = None) -> Optional[Path]:
        """Where the intent template is read from: an override, ``$ESOI_TEMPLATE_SOURCE``, then ``template_source``."""
        chosen = override or os.environ.get(TEMPLATE_ENV) or self.template_source
        if not chosen:
            return None
        path = Path(chosen).expanduser()
        return path if path.is_absolute() else (self.root / path)


KNOWN = {f for f in Config.__dataclass_fields__} - {"root", "source", "structure_note"}
HINTS = get_type_hints(Config)
KINDS = {str: 'a text in quotes, such as "name"', bool: "true or false", int: "a whole number", float: "a number", list: 'a list, such as ["one", "two"]', dict: "a table, with its settings below a line such as [name]"}


def as_written(value: Any) -> str:
    """A value as a person sees it in the file."""
    return "a table" if isinstance(value, dict) else "a list" if isinstance(value, list) else json.dumps(value, default=str, ensure_ascii=False)


def of_another_kind(name: str, hint: Any, value: Any) -> List[str]:
    """What a setting is and what it has to be, in a line, when its value is of another kind; what a list or a table holds is checked too, of a table in a table only that it is one."""
    kind, inside = get_origin(hint) or hint, get_args(hint)
    if kind not in KINDS:
        return []
    if not isinstance(value, (int, float) if kind is float else kind) or (kind in (int, float) and isinstance(value, bool)):
        return [f"{name} is {as_written(value)}, and it has to be {KINDS[kind]}"]
    if kind is list and inside:
        return [line for n, one in enumerate(value, 1) for line in of_another_kind(f"place {n} of {name}", inside[0], one)]
    if kind is dict and inside:
        return [line for key, one in value.items() for line in of_another_kind(f"{name}.{key}", get_origin(inside[1]) or inside[1], one)]
    return []


def holds_specifications(folder: Path) -> bool:
    """Whether a folder holds ESOI specifications (a prose-only folder that happens to share a name does not count)."""
    return any((folder / name).is_file() for name in SPECIFICATION_FILES)


def resolve_structure_dir(root: Path) -> Tuple[str, str]:
    """(folder, note) for a project whose configuration does not set ``structure_dir``. The default ``esoi`` wins when
    it exists; when it does not and exactly one previous default holds specifications, that one is used with a note suggesting
    the rename. Two candidates that both hold specifications are never guessed between: the error names them."""
    root = Path(root)
    previous = [name for name in PREVIOUS_STRUCTURE_DIRS if holds_specifications(root / name)]
    if (root / DEFAULT_STRUCTURE_DIR).is_dir():
        if previous and holds_specifications(root / DEFAULT_STRUCTURE_DIR):
            raise ConfigError(f"both {DEFAULT_STRUCTURE_DIR}/ and {previous[0]}/ hold specifications; set `structure_dir` in the "
                              f"configuration to say which one this project uses")
        return DEFAULT_STRUCTURE_DIR, ""
    if len(previous) > 1:
        raise ConfigError(f"both {previous[0]}/ and {previous[1]}/ hold specifications; set `structure_dir` in the "
                          f"configuration to say which one this project uses")
    if previous:
        return previous[0], (f"note: using {previous[0]}/ (the previous default folder); rename it to the new default with "
                             f"`git mv {previous[0]} {DEFAULT_STRUCTURE_DIR}`, or set `structure_dir = \"{previous[0]}\"` to keep it")
    return DEFAULT_STRUCTURE_DIR, ""


def from_mapping(data: Dict[str, Any], root: Path, source: Optional[Path] = None) -> Config:
    """Build a Config from the parsed TOML table; a key no table knows is an error, so a typo does not pass silently."""
    unknown = [f"There is no setting {key}. {nearest(key, sorted(KNOWN))}" for key in sorted(set(data) - KNOWN)] + unknown_settings(data)
    if unknown:
        raise ConfigError(f"Unknown {plural('key', unknown)} in the configuration{f' in {source.name}' if source else ''}:\n  " + "\n  ".join(unknown))
    if wrong := [line for key, value in data.items() for line in of_another_kind(key, HINTS[key], value)]:
        raise ConfigError(f"The configuration{f' in {source.name}' if source else ''} has {plural('value', wrong)} of another kind than expected:\n  " + "\n  ".join(wrong))
    note = ""
    if "structure_dir" not in data:
        data = dict(data)
        data["structure_dir"], note = resolve_structure_dir(root)
    config = Config(root=root, source=source, **data)
    config.structure_note = note
    return config


def find(start: Path) -> Optional[Path]:
    """The nearest ``esoi.toml``, or ``pyproject.toml`` with a ``[tool.esoi]`` table, from ``start`` upward."""
    start = Path(start).resolve()
    for folder in [start, *start.parents]:
        if (folder / CONFIG_NAME).is_file():
            return folder / CONFIG_NAME
        pyproject = folder / "pyproject.toml"
        if pyproject.is_file():
            try:
                if "esoi" in parsed_toml(pyproject).get("tool", {}):
                    return pyproject
            except tomllib.TOMLDecodeError:
                continue
    return None


def config_file(path: Optional[Path], start: Optional[Path]) -> Optional[Path]:
    """The configuration file named by ``path`` (a file, or a folder holding one), else the nearest from ``start``."""
    if path is None:
        return find(Path(start or Path.cwd()))
    path = Path(path)
    return find(path) or path / CONFIG_NAME if path.is_dir() else path


TOML: Dict[tuple, dict] = {}   # (path, modification time, size) -> what the file parsed to


def parsed_toml(path: Path) -> dict:
    """The parsed configuration file, parsed again only after it changes (a check loads the same few configurations hundreds of times). Each
    caller gets a copy of its own, because building a ``Config`` changes the mapping."""
    info = path.stat()
    key = (str(path), info.st_mtime_ns, info.st_size)
    if key not in TOML:
        TOML[key] = tomllib.loads(path.read_text(encoding="utf-8"))
    return copy.deepcopy(TOML[key])


def load(path: Optional[Path] = None, start: Optional[Path] = None) -> Config:
    """Load the configuration at ``path`` (a file, or a folder holding one), else the nearest from ``start``."""
    path = config_file(path, start)
    if path is None or not Path(path).is_file():
        searched = Path(path) if path is not None else Path(start or Path.cwd()).resolve()
        raise ConfigMissing(f"Nothing is started here yet. To start:\n  esoi init\nNo esoi.toml or [tool.esoi] table found. Searched from: {searched}")
    try:
        data = parsed_toml(Path(path))
    except tomllib.TOMLDecodeError as exc:
        raise ConfigError(f"{path} is not valid TOML ({exc})") from exc
    if Path(path).name == "pyproject.toml":
        data = data.get("tool", {}).get("esoi", {})
    config = from_mapping(data, Path(path).resolve().parent, Path(path).resolve())
    if config.structure_note and config.root not in NOTED:
        NOTED.add(config.root)
        print(config.structure_note, file=sys.stderr)
    return config
