"""The interface of TemplateSyncing: a Protocol declared with ``@solution``, and the arms this solution ships beside it. Importing this module runs nothing."""
from typing import Dict, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.structure.intent_registry.registry import load_project
from esoi.structure.intent_registry.template_sync.templates import sync
from esoi.structure.intent_registry.template_sync.versioning import VersionError, record, report as versioning_report
from esoi.structure.intent_registry.template_sync.versioning import bundled_stamp, describe as describe_version, note as version_note, read_stamp as read_version_stamp, recorded_version, render_stamp, since as versions_since, skill_section, source_identity, stamp_path, template_version

__all__ = ["VersionError", "bundled_stamp", "describe_version", "read_version_stamp", "record", "recorded_version", "render_stamp", "version_note", "versions_since", "skill_section", "source_identity", "stamp_path", "sync", "template_version", "versioning_report"]


@solution("template-sync", kind="evaluate", entry="fields", example=".")
@runtime_checkable
class TemplateSyncing(Protocol):
    """The fields of each kind of specification that the project's intent template asks for."""

    def fields(self, project: str) -> Dict[str, int]: ...


@implementation("template-sync", "template-parser")
class TemplateParser:
    """Reads the template from the parsed copy the repository keeps beside its specifications."""

    def fields(self, project: str) -> Dict[str, int]:
        from esoi.structure.intent_registry import specs
        from esoi.structure.intent_registry.template_sync import template
        cfg, found = load_project(project)
        return {entity: len(rows) for entity, rows in specs.types(template.load_for(cfg)).items()}
