"""Configuration."""
import os, yaml

DEFAULT = {
    "ironclad": {"mode": "enforce", "log_level": "info", "hermetic_builds": True},
    "signing": {"method": "cosign", "transparency_log": True},
    "verification": {"strict": True, "rollback_on_failure": True},
}

class Config:
    def __init__(self, path=None):
        self.path = path or "config/ironclad.yaml"
        self.data = DEFAULT.copy()
    def load(self):
        if os.path.exists(self.path):
            with open(self.path) as f: self._merge(self.data, yaml.safe_load(f) or {})
        return self.data
    def get(self, key, default=None):
        v = self.data
        for k in key.split("."):
            if isinstance(v, dict) and k in v: v = v[k]
            else: return default
        return v
    def _merge(self, b, o):
        for k, v in o.items():
            if k in b and isinstance(b[k], dict) and isinstance(v, dict): self._merge(b[k], v)
            else: b[k] = v
