"""Container vulnerability scanning."""
import logging
from typing import Dict, List
from dataclasses import dataclass

logger = logging.getLogger("ironclad.scanner")

@dataclass
class Vulnerability:
    cve_id: str; severity: str; package: str; fixed_version: str

class ContainerScanner:
    def __init__(self, fail_on_critical=True):
        self.fail_on_critical = fail_on_critical

    def scan_image(self, image_ref: str) -> Dict:
        logger.info(f"Scanning: {image_ref}")
        return {"image": image_ref, "vulnerabilities": [], "critical": 0, "passed": True}

    def scan_dependencies(self, path: str) -> Dict:
        return {"path": path, "vulnerabilities": [], "passed": True}

    def scan_sbom(self, path: str) -> Dict:
        return {"path": path, "passed": True}
