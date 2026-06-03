"""Runtime integrity monitoring after deployment."""
import hashlib, logging, time
from typing import Dict, List, Callable
from pathlib import Path

logger = logging.getLogger("ironclad.monitor")

class IntegrityMonitor:
    """Monitor deployed artifacts for tampering."""

    def __init__(self, check_interval: int = 300):
        self.check_interval = check_interval
        self.baselines: Dict[str, str] = {}  # path -> hash
        self.alerts: List[dict] = []
        self._running = False

    def set_baseline(self, path: str):
        """Set baseline hash for a deployed file."""
        h = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        self.baselines[path] = h
        logger.info(f"Baseline set: {path} -> {h[:16]}")

    def check_all(self) -> bool:
        """Verify all monitored paths against baseline."""
        all_ok = True
        for path, expected in self.baselines.items():
            if not Path(path).exists():
                self._alert(path, "file_missing"); all_ok = False; continue
            actual = hashlib.sha256(Path(path).read_bytes()).hexdigest()
            if actual != expected:
                self._alert(path, "hash_mismatch"); all_ok = False
        return all_ok

    def _alert(self, path: str, reason: str):
        alert = {"path": path, "reason": reason, "timestamp": time.time()}
        self.alerts.append(alert)
        logger.error(f"INTEGRITY ALERT: {path} — {reason}")

    def get_alerts(self) -> List[dict]: return self.alerts
