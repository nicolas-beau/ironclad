"""License compliance checker for dependencies."""
import logging
from typing import List, Dict

logger = logging.getLogger("ironclad.license")

ALLOWED_LICENSES = [
    "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause",
    "ISC", "MPL-2.0", "LGPL-3.0", "GPL-3.0",
]

BLOCKED_LICENSES = ["GPL-2.0", "AGPL-3.0", "EUPL-1.1"]

class LicenseChecker:
    def __init__(self, strict: bool = True):
        self.strict = strict

    def check(self, dependencies: List[Dict]) -> Dict:
        issues = []
        for dep in dependencies:
            license_id = dep.get("license", "unknown")
            if license_id in BLOCKED_LICENSES:
                issues.append({"package": dep["name"], "license": license_id, "reason": "blocked"})
            elif license_id not in ALLOWED_LICENSES and license_id != "unknown":
                issues.append({"package": dep["name"], "license": license_id, "reason": "not in allowlist"})
        passed = len(issues) == 0 if self.strict else True
        return {"passed": passed, "issues": issues, "total_checked": len(dependencies)}
