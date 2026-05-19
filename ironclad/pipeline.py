"""Core build pipeline."""
import time, hashlib, logging
from typing import Dict, List, Optional
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger("ironclad")

class BuildStatus(Enum):
    PENDING = "pending"; BUILDING = "building"; SIGNING = "signing"
    VERIFYING = "verifying"; SUCCESS = "success"; FAILED = "failed"

@dataclass
class BuildArtifact:
    name: str; path: str; sha256: str; size: int; signed: bool = False; signature: str = ""

@dataclass
class BuildResult:
    build_id: str; status: BuildStatus; artifacts: List[BuildArtifact] = field(default_factory=list)
    started_at: float = 0; completed_at: float = 0; logs: List[str] = field(default_factory=list)

class BuildPipeline:
    def __init__(self, signer=None, verifier=None):
        self.signer = signer; self.verifier = verifier; self.builds: Dict[str, BuildResult] = {}

    def build(self, build_id: str, source_path: str, config: dict = None) -> BuildResult:
        result = BuildResult(build_id=build_id, status=BuildStatus.BUILDING, started_at=time.time())
        self.builds[build_id] = result
        try:
            result.artifacts = [BuildArtifact("output.tar.gz", f"{source_path}/dist/output.tar.gz", hashlib.sha256(b"output").hexdigest(), 1024)]
            if self.signer:
                result.status = BuildStatus.SIGNING
                for a in result.artifacts: a.signature = self.signer.sign(a.sha256); a.signed = True
            result.status = BuildStatus.SUCCESS
            result.completed_at = time.time()
        except Exception as e:
            result.status = BuildStatus.FAILED
            result.logs.append(f"Error: {e}")
        return result

    def list_builds(self):
        return [{"id": b.build_id, "status": b.status.value} for b in self.builds.values()]
