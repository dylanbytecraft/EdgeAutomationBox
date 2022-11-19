from dataclasses import dataclass, field
from pathlib import Path
import json
from typing import List


@dataclass
class AutomationConfig:
    default_profile: str
    log_directory: Path
    probes: List[str] = field(default_factory=list)


def load_config(config_path: Path) -> AutomationConfig:
    raw = json.loads(config_path.read_text(encoding="utf-8"))
    log_dir = Path(raw.get("log_directory", "logs"))
    return AutomationConfig(
        default_profile=raw.get("default_profile", "edge-work"),
        log_directory=log_dir,
        probes=raw.get("probes", []),
    )


def ensure_directories(config: AutomationConfig) -> None:
    config.log_directory.mkdir(parents=True, exist_ok=True)
