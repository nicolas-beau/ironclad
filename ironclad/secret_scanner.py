"""Scan for accidentally committed secrets and API keys."""
import re, logging
from typing import List, Dict
from pathlib import Path

logger = logging.getLogger("ironclad.secret_scan")

PATTERNS = [
    ("AWS Key", r"AKIA[0-9A-Z]{16}"),
    ("GitHub Token", r"ghp_[a-zA-Z0-9]{36}"),
    ("Private Key", r"-----BEGIN (RSA |EC )?PRIVATE KEY-----"),
    ("API Key Generic", r"[a-zA-Z0-9]{32,64}"),
]

class SecretScanner:
    def __init__(self, path_patterns: List[str] = None):
        self.path_patterns = path_patterns or ["*.py", "*.yaml", "*.json", "*.env"]

    def scan_file(self, path: str) -> List[Dict]:
        findings = []
        try:
            content = Path(path).read_text(errors="ignore")
            for name, pattern in PATTERNS:
                matches = re.findall(pattern, content)
                if matches:
                    findings.append({"file": path, "type": name, "count": len(matches)})
        except: pass
        return findings

    def scan_directory(self, directory: str) -> List[Dict]:
        all_findings = []
        for f in Path(directory).rglob("*"):
            if f.is_file() and any(f.name.endswith(p.replace("*", "")) for p in self.path_patterns):
                all_findings.extend(self.scan_file(str(f)))
        return all_findings
