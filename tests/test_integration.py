"""Integration test: build -> sign -> verify -> deploy pipeline."""
import pytest
from ironclad.pipeline import BuildPipeline, BuildStatus
from ironclad.signing import ArtifactSigner
from ironclad.verification import ArtifactVerifier
from ironclad.deployer import Deployer, DeployStatus
from ironclad.attestation import Provenance

class TestFullPipeline:
    def test_build_sign_verify_deploy(self):
        signer = ArtifactSigner()
        verifier = ArtifactVerifier()
        pipeline = BuildPipeline(signer=signer, verifier=verifier)
        deployer = Deployer(verifier=verifier)

        # Build
        result = pipeline.build("integration-test", "/tmp/src")
        assert result.status == BuildStatus.SUCCESS
        assert all(a.signed for a in result.artifacts)

        # Provenance
        prov = Provenance()
        attestation = prov.generate("integration-test", "https://github.com/test", "hash", result.artifacts)
        assert prov.verify(attestation)

        # Deploy
        for artifact in result.artifacts:
            deployment = deployer.deploy("dep-test", artifact, "production")
            assert deployment.status == DeployStatus.HEALTHY
