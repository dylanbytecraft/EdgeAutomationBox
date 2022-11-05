from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class AutomationTask:
    name: str
    description: str
    profile: str
    script: str
    priority: int = 0


class TaskRegistry:
    """Keep track of tasks that EdgeBot Notary wants to try next."""

    def __init__(self) -> None:
        self._tasks: Dict[str, AutomationTask] = {}

    def register(self, task: AutomationTask) -> None:
        self._tasks[task.name] = task

    def list_tasks(self) -> List[AutomationTask]:
        return sorted(self._tasks.values(), key=lambda t: -t.priority)

    def next_task(self) -> Optional[AutomationTask]:
        tasks = self.list_tasks()
        if not tasks:
            return None
        return tasks[0]

    def describe_all(self) -> str:
        lines = [f"{task.name} ({task.profile}): {task.description}" for task in self.list_tasks()]
        return "\n".join(lines)
