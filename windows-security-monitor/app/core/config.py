import os
from pathlib import Path


class Settings:
    """Centralized application settings loaded from the environment and .env."""

    _defaults = {
        "APP_NAME": "Windows Security Monitor",
        "APP_VERSION": "2.0.0",
        "DEBUG": False,
        "LOG_LEVEL": "INFO",
        "DATABASE_URL": "sqlite:///./windows_monitor.db",
        "SCHEDULER_ENABLED": True,
        "SCAN_INTERVAL_SECONDS": 300,
    }

    def __init__(self) -> None:
        values = {}
        env_file = Path(".env")
        if env_file.is_file():
            for line in env_file.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    values[key.strip()] = value.strip().strip("\"'")

        for name, default in self._defaults.items():
            raw_value = os.environ.get(name, values.get(name, default))
            if isinstance(default, bool):
                value = raw_value if isinstance(raw_value, bool) else str(raw_value).lower() in {"1", "true", "yes", "on"}
            elif isinstance(default, int):
                value = int(raw_value)
            else:
                value = str(raw_value)
            setattr(self, name, value)


settings = Settings()
