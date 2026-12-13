from datetime import datetime

from pydantic import ValidationError
import pytest

from linco.schemas.interface_stats import InterfaceStats


@pytest.fixture()
def correct_object_kwargs() -> dict[str, object]:
    return {
        "timestamp": datetime.now(),
        "name": "Hello",
        "isup": False,
        "rx_bytes": 4,
        "tx_bytes": 4,
        "rx_packets": 4,
        "tx_packets": 4,
        "rx_errors": 0,
        "tx_errors": 0,
    }


def test_correct_creation(correct_object_kwargs) -> None:
    correct_object = InterfaceStats(**correct_object_kwargs)
    assert isinstance(correct_object, InterfaceStats)
    assert correct_object.name == "Hello"
    assert correct_object.tx_packets == 4


def test_changing_field(correct_object_kwargs) -> None:
    correct_object = InterfaceStats(**correct_object_kwargs)

    with pytest.raises(ValidationError, match="Instance is frozen"):
        correct_object.name = "New name"


def test_new_field(correct_object_kwargs) -> None:
    invalid_kwargs = correct_object_kwargs | {"new_field": 354}

    with pytest.raises(ValidationError, match="Extra inputs are not permitted",):
        InterfaceStats(**invalid_kwargs)


