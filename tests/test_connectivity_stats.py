from pydantic import ValidationError
import pytest


from linco.schemas.connectivity_stats import ConnectivityStats
from schemas_kwargs import get_connectivity_stats_cases


def test_rejects_more_received_than_transmitted() -> None:
    kwargs = get_connectivity_stats_cases()["valid"]

    kwargs["packets_transmitted"] = 1
    kwargs["packets_received"] = 2

    with pytest.raises(ValidationError):
        new_object = ConnectivityStats(**kwargs)

def test_returns_none_when_no_packets_transmitted() -> None:
    kwargs = get_connectivity_stats_cases()["zero"]

    new_object = ConnectivityStats(**kwargs)
    assert new_object.packet_loss_percent is None

def test_returns_100_percent_loss_when_no_packets_received() -> None:
    kwargs = get_connectivity_stats_cases()["zero"]
    kwargs["packets_transmitted"] = 10
    kwargs["packets_received"] = 0

    new_object = ConnectivityStats(**kwargs)
    assert new_object.packet_loss_percent == 100.0

def test_returns_zero_loss_when_all_packets_received() -> None:
    kwargs = get_connectivity_stats_cases()["zero"]
    kwargs["packets_transmitted"] = 10
    kwargs["packets_received"] = 10

    new_object = ConnectivityStats(**kwargs)
    assert new_object.packet_loss_percent == 0.0

def test_returns_50_percent_loss() -> None:

    kwargs = get_connectivity_stats_cases()["zero"]
    kwargs["packets_transmitted"] = 10
    kwargs["packets_received"] = 5

    new_object = ConnectivityStats(**kwargs)
    assert new_object.packet_loss_percent == 50.0
