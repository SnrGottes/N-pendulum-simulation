import copy
import os
import tempfile
from pathlib import Path
from typing import Any, Dict

import tomli_w
import tomllib

class ConfigLoader:
    BASE_DIR = Path(__file__).resolve().parent.parent
    GUI_CONFIG_PATH = BASE_DIR / "config" / "gui_settings.toml"
    GUI_SIMULATION_PATH = BASE_DIR / "config" / "sim_settings.toml"

    _gui_settings_cache: Dict[str, Any] = {}
    _sim_settings_cache: Dict[str, Any] = {}

    @classmethod
    def get_gui_settings(cls) -> Dict[str, Any]:
        if cls._gui_settings_cache:
            return cls._gui_settings_cache
        if not cls.GUI_CONFIG_PATH.exists():
            raise FileNotFoundError(
                f"Critical error: The UI configuration file was not found at the specified path: {cls.GUI_CONFIG_PATH}"
            )
        with open(cls.GUI_CONFIG_PATH, "rb") as f:
            cls._gui_settings_cache = tomllib.load(f)

        return cls._gui_settings_cache

    @classmethod
    def get_sim_settings(cls) -> Dict[str, Any]:
        if cls._sim_settings_cache:
            return cls._sim_settings_cache
        if not cls.GUI_SIMULATION_PATH.exists():
            raise FileNotFoundError(
                f"Critical error: The UI configuration file was not found at the specified path: {cls.GUI_CONFIG_PATH}"
            )
        with open(cls.GUI_SIMULATION_PATH, "rb") as f:
            cls._sim_settings_cache = tomllib.load(f)

        return cls._sim_settings_cache

    @staticmethod
    def _deep_merge(base: Dict[str, Any], updates: Dict[str, Any]) -> Dict[str, Any]:
        for key, value in updates.items():
            if isinstance(value, dict) and isinstance(base.get(key), dict):
                ConfigLoader._deep_merge(base[key], value)
            else:
                base[key] = value
        return base

    @classmethod
    def update_sim_settings(cls, updates: Dict[str, Any]) -> Dict[str, Any]:
        merged = cls._deep_merge(copy.deepcopy(cls.get_sim_settings()), updates)

        path = cls.GUI_SIMULATION_PATH
        fd, tmp_name = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
        try:
            with os.fdopen(fd, "wb") as f:
                tomli_w.dump(merged, f)
            os.replace(tmp_name, path)
        except Exception:
            Path(tmp_name).unlink(missing_ok=True)
            raise

        cls._sim_settings_cache = merged
        return merged