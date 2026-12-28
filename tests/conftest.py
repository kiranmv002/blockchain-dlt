"""Shared pytest helpers for loading modules from hyphenated directories."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent


def load_module(relative_path: str, module_name: str | None = None) -> ModuleType:
    """Dynamically load a Python file relative to the repository root."""
    file_path = REPO_ROOT / relative_path
    if not file_path.exists():
        raise FileNotFoundError(f"Module file not found: {file_path}")

    name = module_name or file_path.stem
    spec = importlib.util.spec_from_file_location(name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not create module spec for {file_path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module
