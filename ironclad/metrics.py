"""Prometheus metrics."""
from typing import Dict

class MetricsCollector:
    def __init__(self): self.counters: Dict[str, int] = {}; self.gauges: Dict[str, float] = {}
    def inc(self, n, v=1): self.counters[n] = self.counters.get(n, 0) + v
    def gauge(self, n, v): self.gauges[n] = v
    def export_prometheus(self): return "\n".join(f"ironclad_{k} {v}" for k, v in {**self.counters, **self.gauges}.items()) + "\n"
metrics = MetricsCollector()
