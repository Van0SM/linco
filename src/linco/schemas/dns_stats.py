from datetime import datetime
from typing import Self

from pydantic import (
    BaseModel,
    ConfigDict,
    NonNegativeFloat,
    model_validator
)

class DnsStats(BaseModel):
    """Represent DNS query statistics."""

    model_config = ConfigDict(frozen=True, extra="forbid",)

    timestamp: datetime
    domain: str # TODO: make a list of available domains to use
    success: bool
    response_time_ms: NonNegativeFloat | None = None

    @model_validator(mode="after")
    def check_response_time(self) -> Self:
        """Ensure response time is present only for successful DNS queries."""
        if not self.success and self.response_time_ms is not None:
            raise ValueError(
                "Response time must be None when DNS query fails."
            )
        return self
