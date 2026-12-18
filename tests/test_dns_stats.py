from pydantic import ValidationError
import pytest

from linco.schemas.dns_stats import DnsStats
from schemas_kwargs import get_dns_stats_cases


def test_rejects_response_time_when_query_fails() -> None:
    kwargs = get_dns_stats_cases()["failure"]
    kwargs["response_time_ms"] = 5.0

    with pytest.raises(ValidationError):
        new_object = DnsStats(**kwargs)

def test_accepts_response_time_when_queru_succeeds() -> None:
    kwargs = get_dns_stats_cases()["success"]
    kwargs["response_time_ms"] = 5

    new_object = DnsStats(**kwargs)
    assert new_object.check_response_time == 5
