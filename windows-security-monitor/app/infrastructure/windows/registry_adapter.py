from typing import Any


class RegistryAdapter:
    """Adapter for read-only Windows Registry queries."""

    def read_key(self, hive: str, path: str, key: str) -> Any:
        return None
