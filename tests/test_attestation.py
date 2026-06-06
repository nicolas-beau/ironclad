import pytest
from ironclad.attestation import Provenance
from ironclad.pipeline import BuildArtifact

class TestProvenance:
    def test_generate(self):
        p = Provenance()
        a = BuildArtifact("app", "/tmp/app", "hash123", 1024)
        prov = p.generate("build-1", "https://github.com/test", "sha", [a])
        assert "_type" in prov
        assert len(prov["subject"]) == 1

    def test_verify(self):
        p = Provenance()
        assert p.verify({"_type": "test", "predicate": {}})
        assert not p.verify({})
