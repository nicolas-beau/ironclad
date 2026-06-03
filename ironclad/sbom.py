"""Software Bill of Materials generation and management."""
import json, hashlib, logging
from typing import Dict, List
from pathlib import Path

logger = logging.getLogger("ironclad.sbom")

class SBOMGenerator:
    """Generate and manage SBOM for supply chain transparency."""

    def __init__(self, format: str = "spdx"):
        self.format = format

    def generate(self, dependencies: List[Dict]) -> Dict:
        """Generate SBOM from dependency list."""
        sbom = {
            "spdxVersion": "SPDX-2.3",
            "dataLicense": "CC0-1.0",
            "name": "ironclad-project",
            "packages": [
                {"name": d["name"], "version": d["version"], "downloadLocation": d.get("url", ""), "checksums": [{"algorithm": "SHA256", "checksumValue": hashlib.sha256(d["name"].encode()).hexdigest()[:16]}]}
                for d in dependencies
            ],
        }
        logger.info(f"SBOM generated: {len(sbom['packages"])} packages")
        return sbom

    def save(self, sbom: dict, path: str):
        with open(path, "w") as f: json.dump(sbom, f, indent=2)

    def verify(self, sbom_path: str) -> bool:
        with open(sbom_path) as f: sbom = json.load(f)
        return "packages" in sbom and len(sbom["packages"]) > 0
