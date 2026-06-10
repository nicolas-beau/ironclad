import pytest
from ironclad.network_policy import NetworkEnforcer

class TestNetworkPolicy:
    def test_enforce_hermetic(self):
        e = NetworkEnforcer()
        assert e.enforce("hermetic-build")

    def test_get_rules(self):
        e = NetworkEnforcer()
        rules = e.get_active_rules()
        assert "hermetic-build" in rules
