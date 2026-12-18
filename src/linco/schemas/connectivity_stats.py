from datetime import datetime
from typing import Self

from pydantic import (
    BaseModel,
    ConfigDict,
    IPvAnyAddress,
    Field,
    NonNegativeFloat,
    model_validator,
)

class ConnectivityStats(BaseModel):
    """Reresent a connection stats for an external node."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    timestamp: datetime
    target: IPvAnyAddress
    packets_transmitted: int = Field(ge=0)
    packets_received: int = Field(ge=0)
    avg_rtt_ms: NonNegativeFloat | None = None

    @model_validator(mode="after")
    def validate_packets(self) -> Self:
        if self.packets_received > self.packets_transmitted:
            raise ValueError(
                f"Received more packets than transmitted"
            )
        return self

    @property
    def packet_loss_percent(self) -> float | None:
        if self.packets_transmitted == 0:
            return None
        return round(
            (
                (self.packets_transmitted - self.packets_received)
                / self.packets_transmitted
                * 100
            ),
            2
        )
