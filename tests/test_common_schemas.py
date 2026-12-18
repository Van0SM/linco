from pydantic import ValidationError
import pytest

from linco.schemas.interface_stats import InterfaceStats
from linco.schemas.connectivity_stats import ConnectivityStats
from linco.schemas.dns_stats import DnsStats

from schemas_kwargs import (
    get_interface_stats_cases,
    get_connectivity_stats_cases,
    get_dns_stats_cases,
)


@pytest.mark.parametrize(
    "schema,cases",
    [
        (InterfaceStats, get_interface_stats_cases()),
        (ConnectivityStats, get_connectivity_stats_cases()),
        (DnsStats, get_dns_stats_cases()),
    ])
class TestCommonSchemasTests:

    def test_correct_creation(
        self,
        schema: type,
        cases: dict[str, dict[str, object]],
    ) -> None:
        """Check schema creation with valid kwargs."""

        for case_name, case_kwargs in cases.items():
            new_object = schema(**case_kwargs)

            assert isinstance(new_object, schema)

            for field_name, expected_value in case_kwargs.items():
                actual_value = getattr(new_object, field_name)

                assert actual_value == expected_value, (
                    f"{schema.__name__} case '{case_name}', "
                    f"field '{field_name}' has an unexpected_value"
                )

    
    def test_changing_field(
        self,
        schema: type,
        cases: dict[str, dict[str, object]],
    ) -> None:

        for case_name, case_kwargs in cases.items():
            new_object = schema(**case_kwargs)

            field_name = next(iter(case_kwargs))

            with pytest.raises(ValidationError):
                setattr(new_object, field_name, case_kwargs[field_name],)


    def test_new_field(
        self,
        schema: type,
        cases: dict[str, dict[str, object]],
    ) -> None:

        for case_kwargs in cases.values():
            wrong_kwargs = case_kwargs | {"new_field": "hello"}
            
            with pytest.raises(ValidationError):
                schema(**wrong_kwargs)


