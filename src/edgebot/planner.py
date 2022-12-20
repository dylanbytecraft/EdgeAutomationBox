from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Optional

from .configuration import AutomationConfig
from .registry import TaskRegistry, AutomationTask


@dataclass
class SessionPlan:
    task: AutomationTask
    scheduled_at: datetime
    note: str


class Planner:
    def __init__(self, config: AutomationConfig, registry: TaskRegistry) -> None:
        self.config = config
        self.registry = registry

    def prepare_next(self, motivation: str) -> Optional[SessionPlan]:
        target = self.registry.next_task()
        if not target:
            return None
        plan = SessionPlan(
            task=target,
            scheduled_at=datetime.now(),
            note=motivation,
        )
        return plan

    def write_plan(self, plan: SessionPlan) -> Path:
        plan_dir = self.config.log_directory / "plans"
        plan_dir.mkdir(parents=True, exist_ok=True)
        plan_path = plan_dir / f"plan-{plan.scheduled_at.isoformat(timespec='minutes')}.md"
        plan_path.write_text(
            f"# Session plan\n\n- {plan.task.name}\n- {plan.note}\n", encoding="utf-8"
        )
        return plan_path
