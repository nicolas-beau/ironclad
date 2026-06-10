import pytest, tempfile, os
from ironclad.secret_scanner import SecretScanner

class TestSecretScanner:
    def test_detect_aws_key(self):
        scanner = SecretScanner()
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
            f.write("key = 'AKIAIOSFODNN7EXAMPLE'")
            path = f.name
        findings = scanner.scan_file(path)
        os.unlink(path)
        assert any(f["type"] == "AWS Key" for f in findings)

    def test_detect_private_key(self):
        scanner = SecretScanner()
        with tempfile.NamedTemporaryFile(mode="w", suffix=".pem", delete=False) as f:
            f.write("-----BEGIN RSA PRIVATE KEY-----\nMIIEpAIBAAKCAQEA")
            path = f.name
        findings = scanner.scan_file(path)
        os.unlink(path)
        assert any(f["type"] == "Private Key" for f in findings)
