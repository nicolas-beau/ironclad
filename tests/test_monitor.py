import pytest, tempfile, os
from ironclad.monitor import IntegrityMonitor

class TestMonitor:
    def test_baseline_and_check(self):
        m = IntegrityMonitor()
        with tempfile.NamedTemporaryFile(delete=False, mode="w") as f:
            f.write("test content")
            path = f.name
        m.set_baseline(path)
        assert m.check_all()
        os.unlink(path)
