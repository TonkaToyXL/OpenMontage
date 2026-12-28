"""Canonical repository paths — single source of truth.

The projects root is the most load-bearing path in the system: checkpoints
are written under it, tool events are attributed against it, and the Backlot
board watches it. Define it once.
"""

from __future__ import annotations

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# Overridable for staging/screenshots/tests. Everything — checkpoint writes,
# event attribution, the Backlot board — follows the same root.
PROJECTS_DIR = Path(os.environ.get("OPENMONTAGE_PROJECTS_DIR") or (REPO_ROOT / "projects"))


def resolve_project_path(project_dir: Path, path: Path) -> Path | None:
    """Resolve an existing path only if it stays within the project."""
    try:
        resolved = path.resolve(strict=True)
        resolved.relative_to(project_dir.resolve())
    except (OSError, RuntimeError, ValueError):
        return None
    return resolved
