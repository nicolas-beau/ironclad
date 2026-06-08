"""Audit logging with hash chain integrity for compliance."""
import json, hashlib, logging, time
from pathlib import Path
from typing import Optional, Dict, Any
from dataclasses import dataclass, asdict

logger = logging.getLogger("ironclad.audit")

@dataclass
class AuditEntry:
    timestamp: float
    event: str
    actor: str
    target: str
    result: str
    details: Dict[str, Any]

class AuditLogger:
    """Tamper-proof audit log with hash chain."""

    def __init__(self, log_path: str = "logs/audit.jsonl"):
        self.path = Path(log_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.entries: list = []
        self._chain: list = []

    def log(self, entry: AuditEntry):
        entry_dict = asdict(entry)
        prev = self._chain[-1] if self._chain else "genesis"
        chain_hash = hashlib.sha256((prev + json.dumps(entry_dict, sort_keys=True)).encode()).hexdigest()
        entry_dict["_chain_hash"] = chain_hash
        self.entries.append(entry_dict)
        self._chain.append(chain_hash)
        with open(self.path, "a") as f: f.write(json.dumps(entry_dict) + "\n")

    def verify_chain(self) -> bool:
        prev = "genesis"
        for entry in self.entries:
            h = entry.get("_chain_hash")
            actual = hashlib.sha256((prev + json.dumps({k:v for k,v in entry.items() if k!="_chain_hash"}, sort_keys=True)).encode()).hexdigest()
            if actual != h: return False
            prev = h
        return True

    def query(self, event: Optional[str] = None) -> list:
        if event: return [e for e in self.entries if e["event"] == event]
        return self.entries
