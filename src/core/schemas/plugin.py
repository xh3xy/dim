from typing import Any

from ninja import Schema

from src.core.enums.workflow_trigger import WorkflowTrigger


class PluginTemplateStep(Schema):
    method: str
    config: dict[str, Any] | None = None
    enabled: bool | None = None


class PluginTemplate(Schema):
    name: str
    title: str
    description: str
    trigger: WorkflowTrigger
    steps: list[PluginTemplateStep]
    ui_hints: list[str]
