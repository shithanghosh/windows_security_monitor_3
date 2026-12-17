from typing import Any
from pydantic import BaseModel


class SecurityRule(BaseModel):
    check_id: str
    title: str
    condition_key: str
    condition_value: Any
