from abc import ABC, abstractmethod
from typing import Any


class BaseCollector(ABC):
    """Contract for all Windows telemetry collectors."""

    @abstractmethod
    def collect(self) -> dict[str, Any]:
        pass
