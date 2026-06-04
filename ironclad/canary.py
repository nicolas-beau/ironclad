"""Canary deployment with percentage-based rollout."""
import logging, time
from typing import Callable
from dataclasses import dataclass
from enum import Enum

logger = logging.getLogger("ironclad.canary")

class CanaryStatus(Enum):
    ROLLING = "rolling"; MONITORING = "monitoring"; COMPLETE = "complete"; ROLLED_BACK = "rolled_back"

@dataclass
class CanaryDeployment:
    deploy_id: str
    target_percentage: int
    current_percentage: int
    status: CanaryStatus
    started_at: float


class CanaryDeployer:
    """Gradual rollout with automated monitoring."""

    def __init__(self, target_percentage: int = 10, step_interval: int = 300):
        self.target_percentage = target_percentage
        self.step_interval = step_interval
        self.health_check: Callable = None

    def set_health_check(self, check: Callable):
        self.health_check = check

    def deploy(self, deploy_id: str, artifact, target: str) -> CanaryDeployment:
        canary = CanaryDeployment(
            deploy_id=deploy_id, target_percentage=self.target_percentage,
            current_percentage=0, status=CanaryStatus.ROLLING, started_at=time.time(),
        )
        logger.info(f"Canary deploy: {deploy_id} -> {self.target_percentage}%")

        # Step through percentages
        for pct in range(0, self.target_percentage + 1, max(1, self.target_percentage // 5)):
            canary.current_percentage = pct
            if self.health_check and not self.health_check():
                canary.status = CanaryStatus.ROLLED_BACK
                logger.warning(f"Canary rolled back at {pct}%")
                return canary

        canary.status = CanaryStatus.COMPLETE
        canary.current_percentage = self.target_percentage
        logger.info(f"Canary complete: {deploy_id}")
        return canary
