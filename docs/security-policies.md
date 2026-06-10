# Security Policies

## Build Policies
- All builds must be hermetic (no network access)
- All artifacts must be signed
- SBOM required for every build
- Secret scanning before commit

## Deploy Policies
- Artifacts must pass verification before deploy
- Health checks required
- Auto-rollback on failure
- Canary rollout for major changes

## License Policies
- Blocked: GPL-2.0, AGPL-3.0
- Requires approval: LGPL, GPL-3.0
- Allowed: MIT, Apache-2.0, BSD, ISC, MPL-2.0
