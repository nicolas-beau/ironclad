import pytest
from ironclad.deployer import Deployer, DeployStatus
from ironclad.pipeline import BuildArtifact

class TestDeployer:
    def test_deploy_success(self):
        d = Deployer()
        a = BuildArtifact("app", "/tmp/app", "abc", 100)
        r = d.deploy("dep-1", a, "prod")
        assert r.status == DeployStatus.HEALTHY

    def test_deploy_history(self):
        d = Deployer()
        a = BuildArtifact("app", "/tmp/app", "abc", 100)
        d.deploy("dep-1", a, "prod")
        assert "dep-1" in d.deployments
