import pytest
from ironclad.build_cache import BuildCache

class TestBuildCache:
    def test_put_and_get(self):
        cache = BuildCache("/tmp/test-cache")
        cache.put("hash123", "/tmp/artifact")
        assert cache.get("hash123") == "/tmp/artifact"

    def test_invalidate(self):
        cache = BuildCache("/tmp/test-cache")
        cache.put("hash456", "/tmp/artifact")
        cache.invalidate("hash456")
        assert cache.get("hash456") is None
