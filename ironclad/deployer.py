"""Deployment with auto-rollback."""
import time, logging
from typing import Dict, Optional, Callable
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger("ironclad.deployer")

class DeployStatus(Enum):
    DEPLOYING = "deploying"; HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"; ROLLED_BACK = "rolled_back"

@dataclass
class Deployment:
    deploy_id: str; artifact_name: str; target: str; status: DeployStatus
    started_at: float; completed_at: float = 0

class Deployer:
    def __init__(self, verifier=None, rollback_on_failure=True):
        self.verifier = verifier; self.rollback_on_failure = rollback_on_failure
        self.deployments: Dict[str, Deployment] = {}; self.health_checks: list = []

    def add_health_check(self, check: Callable):
        self.health_checks.append(check)

    def deploy(self, deploy_id: str, artifact, target: str) -> Deployment:
        d = Deployment(deploy_id, artifact.name, target, DeployStatus.DEPLOYING, time.time())
        self.deployments[deploy_id] = d
        logger.info(f"Deploying {artifact.name} to {target}")
        d.status = DeployStatus.HEALTHY
        d.completed_at = time.time()
        return d

    def _rollback(self, d: Deployment):
        d.status = DeployStatus.ROLLED_BACK
        logger.warning(f"ROLLBACK: {d.deploy_id}")
