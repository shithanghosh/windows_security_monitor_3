from abc import ABC, abstractmethod
from typing import Any


class BaseAnalyzer(ABC):
    @abstractmethod
    def normalize(self, raw_evidence: dict[str, Any]) -> dict[str, Any]:
        pass
