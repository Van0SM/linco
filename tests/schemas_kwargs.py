from datetime import datetime, timezone
from ipaddress import IPv4Address

from linco.schemas import connectivity_stats


def get_interface_stats_cases() -> dict[str, dict[str, object]]:
    """Return valid and zero kwargs for InterfaceStats scheme."""
    return {
        "valid": INTERFACE_STATS_VALID_KWARGS.copy(),
        "zero": INTERFACE_STATS_ZERO_KWARGS.copy(),
    }

def get_connectivity_stats_cases() -> dict[str, dict[str, object]]:
    """Return valid and zero kwargs for ConnectivityStats scheme."""
    return {
        "valid": CONNECTIVITY_STATS_VALID_KWARGS.copy(),
        "zero": CONNECTIVITY_STATS_ZERO_KWARGS.copy(),
    }

def get_dns_stats_cases() -> dict[str, dict[str, object]]:
    """Return success and failure kwargs for DnsStats scheme."""
    return {
        "success": DNS_STATS_SUCCESS_KWARGS.copy(),
        "failure": DNS_STATS_FAILURE_KWARGS.copy(),
    }


INTERFACE_STATS_VALID_KWARGS = {
        "timestamp": datetime.now(timezone.utc),
        "name": "Hello",
        "isup": True,
        "rx_bytes": 4,
        "tx_bytes": 4,
        "rx_packets": 4,
        "tx_packets": 4,
        "rx_errors": 0,
        "tx_errors": 0,
    }

INTERFACE_STATS_ZERO_KWARGS = {
        "timestamp": datetime.now(timezone.utc),
        "name": "Hello",
        "isup": False,
        "rx_bytes": 0,
        "tx_bytes": 0,
        "rx_packets": 0,
        "tx_packets": 0,
        "rx_errors": 0,
        "tx_errors": 0,
    }


CONNECTIVITY_STATS_VALID_KWARGS = {
        "timestamp": datetime.now(timezone.utc),
        "target": IPv4Address("8.8.8.8"),
        "packets_transmitted": 5,
        "packets_received": 2,
        "avg_rtt_ms": 5.3,
    }

CONNECTIVITY_STATS_ZERO_KWARGS = {
        "timestamp": datetime.now(timezone.utc),
        "target": IPv4Address("8.8.8.8"),
        "packets_transmitted": 0,
        "packets_received": 0,
    }



DNS_STATS_SUCCESS_KWARGS = {
        "timestamp": datetime.now(timezone.utc),
        "domain": "some_domain.com",
        "success": True,
        "response_time_ms": 3.4,
    }

DNS_STATS_FAILURE_KWARGS = {
        "timestamp": datetime.now(timezone.utc),
        "domain": "some_domain.com",
        "success": False,
        "response_time_ms": None,
    }
