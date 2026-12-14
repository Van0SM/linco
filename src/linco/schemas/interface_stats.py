from datetime import datetime
from typing_extensions import Self

from pydantic import (
    BaseModel,
    ConfigDict,
    NonNegativeInt,
)

class InterfaceStats(BaseModel):
    """Represent network interface statistics."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    timestamp: datetime
    name: str
    isup: bool
    tx_bytes: NonNegativeInt
    tx_packets: NonNegativeInt
    tx_errors: NonNegativeInt
    rx_errors: NonNegativeInt
    rx_bytes: NonNegativeInt
    rx_packets: NonNegativeInt


