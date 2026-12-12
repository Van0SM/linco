from pydantic import BaseModel, ConfigDict

from linco.schemas.interface_stats import InterfaceStats
from linco.schemas.connectivity_stats import ConnectivityStats
from linco.schemas.dns_stats import DnsStats


class NetworkSnapshot(BaseModel):
    """
    Represent a snapshot of network measurements
    collected at a specific time.
    """

    interface_stats: tuple[InterfaceStats, ...]
    connectivity_stats: tuple[ConnectivityStats, ...]
    dns_stats: tuple[DnsStats, ...]

