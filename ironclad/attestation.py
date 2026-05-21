"""SLSA provenance attestation."""
import json, time, hashlib, logging
from typing import Dict, Any

logger = logging.getLogger("ironclad.attestation")

class Provenance:
    def __init__(self, builder_id="ironclad-v1"):
        self.builder_id = builder_id

    def generate(self, build_id: str, source_url: str, source_hash: str, artifacts: list) -> Dict[str, Any]:
        return {
            "_type": "https://in-toto.io/Statement/v1",
            "predicateType": "https://slsa.dev/provenance/v1",
            "subject": [{"name": a.name, "digest": {"sha256": a.sha256}} for a in artifacts],
            "predicate": {
                "buildDefinition": {"buildType": "https://ironclad.dev/build/v1", "externalParameters": {}},
                "runDetails": {"builder": {"id": self.builder_id}, "metadata": {"invocationId": build_id}},
            },
        }

    def verify(self, provenance: dict) -> bool:
        return "_type" in provenance and "predicate" in provenance

    def save(self, provenance: dict, path: str):
        with open(path, "w") as f: json.dump(provenance, f, indent=2)
