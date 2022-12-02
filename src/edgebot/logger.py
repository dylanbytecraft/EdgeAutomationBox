from datetime import datetime
from pathlib import Path


def append_run_entry(log_directory: Path, task_name: str, success: bool, note: str) -> None:
    """Append a human-readable line to the session log."""
    log_directory.mkdir(parents=True, exist_ok=True)
    entry_path = log_directory / "EdgeBotNotary.log"
    timestamp = datetime.utcnow().isoformat(timespec="seconds")
    status = "SUCCESS" if success else "FAILURE"
    line = f"{timestamp} | {status} | {task_name} | {note}\n"
    entry_path.write_text(entry_path.read_text(encoding="utf-8") + line, encoding="utf-8")


def summarize_recent(log_directory: Path, lines: int = 5) -> str:
    log_path = log_directory / "EdgeBotNotary.log"
    if not log_path.exists():
        return "No logs yet."
    with log_path.open(encoding="utf-8") as handle:
        all_lines = handle.readlines()
    return "".join(all_lines[-lines:])
