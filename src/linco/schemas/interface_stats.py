from datetime import datetime

from pydantic import BaseModel, ConfigDict

class InterfaceStats(BaseModel):
    """Represent network interface statistics."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    timestamp: datetime
    name: str
    isup: bool
    rx_bytes: int
    tx_bytes: int
    rx_packets: int
    tx_packets: int
    rx_errors: int
    tx_errors: int
