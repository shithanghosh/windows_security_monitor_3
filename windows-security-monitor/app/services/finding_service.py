from app.models.finding import Finding
from app.repositories.finding_repository import FindingRepository


class FindingService:
    def __init__(self, repository: FindingRepository) -> None:
        self._repository = repository

    def list_findings(self) -> list[Finding]:
        return self._repository.get_all_findings()
