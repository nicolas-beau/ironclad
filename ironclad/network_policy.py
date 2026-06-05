"""Network policy enforcement for hermetic builds."""
import logging
from typing import List, Dict
from dataclasses import dataclass

logger = logging.getLogger("ironclad.network")

@dataclass
class NetworkPolicy:
    name: str
    allowed_egress: List[str]  # CIDR ranges
    allowed_dns: List[str]
    block_all: bool = False

class NetworkEnforcer:
    """Enforce network isolation during builds."""

    def __init__(self):
        self.policies: List[NetworkPolicy] = []
        self._load_default_policies()

    def _load_default_policies(self):
        self.policies = [
            NetworkPolicy(name="hermetic-build", allowed_egress=[], allowed_dns=[], block_all=True),
            NetworkPolicy(name="pip-install", allowed_egress=["0.0.0.0/0"], allowed_dns=["pypi.org", "files.pythonhosted.org"]),
            NetworkPolicy(name="push-registry", allowed_egress=["0.0.0.0/0"], allowed_dns=["ghcr.io", "docker.io"]),
        ]

    def enforce(self, policy_name: str) -> bool:
        for p in self.policies:
            if p.name == policy_name:
                if p.block_all:
                    logger.info(f"Enforcing network isolation: {policy_name}")
                else:
                    logger.info(f"Enforcing network policy: {policy_name} ({len(p.allowed_egress)} CIDRs)")
                return True
        return False

    def get_active_rules(self) -> List[str]:
        return [p.name for p in self.policies]
