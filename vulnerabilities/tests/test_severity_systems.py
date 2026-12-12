import pytest

from vulnerabilities.severity_systems import EPSS
from vulnerabilities.severity_systems import ScoringSystem


def test_scoring_system_methods_raise_not_implemented():
    system = ScoringSystem(
        identifier="custom_test_system",
        name="Custom Test System",
        url="https://example.com/scoring",
    )

    with pytest.raises(NotImplementedError):
        system.compute("CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H")

    with pytest.raises(NotImplementedError):
        system.get("CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H")


def test_epss_compute_raises_not_implemented():
    with pytest.raises(NotImplementedError):
        EPSS.compute("0.5")
