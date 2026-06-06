import pytest
from ironclad.scanner import ContainerScanner

class TestScanner:
    def test_scan_image(self):
        s = ContainerScanner()
        r = s.scan_image("ghcr.io/test:v1")
        assert r["passed"]

    def test_scan_dependencies(self):
        s = ContainerScanner()
        r = s.scan_dependencies("requirements.txt")
        assert r["passed"]
