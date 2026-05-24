import pytest
from ironclad.signing import ArtifactSigner

class TestSigning:
    def test_sign_verify(self):
        s = ArtifactSigner()
        sig = s.sign("hash123")
        assert s.verify("hash123", sig)

    def test_verify_wrong(self):
        assert not ArtifactSigner().verify("hash123", "wrong")
