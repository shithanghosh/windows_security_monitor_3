from pydantic import BaseModel


class Recommendation(BaseModel):
    check_id: str
    action: str
    requires_approval: bool
    automatic_remediation: bool
