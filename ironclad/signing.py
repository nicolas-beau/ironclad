"""Artifact signing."""
import hashlib, logging
from typing import Optional

logger = logging.getLogger("ironclad.signing")

class ArtifactSigner:
    def __init__(self, method: str = "cosign"):
        self.method = method; self.signatures = []

    def sign(self, artifact_hash: str) -> str:
        sig = hashlib.sha256(f"{artifact_hash}:signed".encode()).hexdigest()
        self.signatures.append({"hash": artifact_hash[:16], "sig": sig[:16]})
        return sig

    def verify(self, artifact_hash: str, signature: str) -> bool:
        return signature == hashlib.sha256(f"{artifact_hash}:signed".encode()).hexdigest()

    def sign_container(self, image_ref: str) -> str:
        return self.sign(hashlib.sha256(image_ref.encode()).hexdigest())
