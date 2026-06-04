"""Build cache for faster incremental builds."""
import hashlib, json, logging, time
from pathlib import Path
from typing import Optional

logger = logging.getLogger("ironclad.cache")

class BuildCache:
    """Cache build artifacts based on content hash."""

    def __init__(self, cache_dir: str = ".ironclad-cache/"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(exist_ok=True)
        self.cache_index = self.cache_dir / "index.json"
        self._load_index()

    def _load_index(self):
        if self.cache_index.exists():
            with open(self.cache_index) as f: self.index = json.load(f)
        else: self.index = {}

    def _save_index(self):
        with open(self.cache_index, "w") as f: json.dump(self.index, f)

    def get(self, content_hash: str) -> Optional[str]:
        return self.index.get(content_hash)

    def put(self, content_hash: str, artifact_path: str):
        self.index[content_hash] = artifact_path
        self._save_index()

    def invalidate(self, content_hash: str):
        self.index.pop(content_hash, None)
        self._save_index()

    def stats(self) -> dict:
        return {"cached": len(self.index)}
