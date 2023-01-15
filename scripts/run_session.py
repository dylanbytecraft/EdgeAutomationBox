#!/usr/bin/env python3
"""Small CLI to plan and log a single EdgeBot Notary session."""

from pathlib import Path
import sys

from edgebot.configuration import load_config, ensure_directories
from edgebot.logger import append_run_entry
from edgebot.planner import Planner
from edgebot.registry import TaskRegistry, AutomationTask


def main(config_path: Path, motivation: str) -> None:
    config = load_config(config_path)
    ensure_directories(config)

    registry = TaskRegistry()
    registry.register(AutomationTask(
        name="archive tab sweeper",
        description="Toggle dark mode on a handful of archived tabs to check repaint timing.",
        profile="edge-work",
        script="scripts/sweep_tabs.ps1",
        priority=10,
    ))

    planner = Planner(config, registry)
    plan = planner.prepare_next(motivation)

    if not plan:
        print("No tasks registered yet.")
        sys.exit(1)

    planner.write_plan(plan)
    append_run_entry(config.log_directory, plan.task.name, True, "Planner created draft")
    print(f"Scheduled: {plan.task.name}")


if __name__ == "__main__":
    root = Path(__file__).parents[1]
    default_config = root / "configs" / "edgebot-config.json"
    main(default_config, "initial draft of plan")
