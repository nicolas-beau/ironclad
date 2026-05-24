import pytest
from ironclad.pipeline import BuildPipeline, BuildStatus
from ironclad.signing import ArtifactSigner
from ironclad.verification import ArtifactVerifier

class TestBuildPipeline:
    def test_build_success(self):
        p = BuildPipeline(signer=ArtifactSigner(), verifier=ArtifactVerifier())
        r = p.build("t1", "/tmp/src")
        assert r.status == BuildStatus.SUCCESS
        assert len(r.artifacts) > 0

    def test_artifacts_signed(self):
        p = BuildPipeline(signer=ArtifactSigner())
        r = p.build("t2", "/tmp/src")
        for a in r.artifacts: assert a.signed
