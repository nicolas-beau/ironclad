import pytest
from ironclad.sbom import SBOMGenerator

class TestSBOM:
    def test_generate(self):
        gen = SBOMGenerator()
        deps = [{"name": "pytest", "version": "7.0", "url": "https://pypi.org"}]
        sbom = gen.generate(deps)
        assert len(sbom["packages"]) == 1
