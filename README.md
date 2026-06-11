# ⚙️ Ironclad

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-alpha-red.svg)]()

Secure build pipeline and deployment orchestration for the Obsidian Labs security platform.

## What It Does

| Feature | Description |
|---------|-------------|
| 🏗️ Hermetic Builds | Network-isolated, reproducible builds |
| ✍️ Artifact Signing | Cosign-based signing with transparency log |
| 📋 SLSA Attestation | Level 3 supply chain provenance |
| 🔍 Verification | Signature check before deployment |
| 🔄 Auto-Rollback | Integrity failure triggers rollback |
| 🐤 Canary Deploy | Percentage-based gradual rollout |
| 🛡️ Container Scanning | Vulnerability scanning |
| 📄 SBOM | Software Bill of Materials generation |
| 🔑 Secret Scanning | Detect leaked credentials |
| 📜 License Checking | License compliance enforcement |
| 📊 Audit Logging | Tamper-proof compliance logs |
| 🌐 Network Policy | Build isolation enforcement |

## Pipeline

```
[Source] → [Secret Scan] → [Build] → [Sign] → [SBOM] → [Verify] → [Canary] → [Deploy] → [Monitor]
```

## Ecosystem

| Component | Integration |
|-----------|-------------|
| [obsidian-labs](https://github.com/nicolas-beau/obsidian-labs) | Architecture docs |
| [phantom-veil](https://github.com/nicolas-beau/phantom-veil) | Encrypted artifact storage |
| [specter-net](https://github.com/nicolas-beau/specter-net) | Runtime integrity monitoring |
| [cerebro](https://github.com/nicolas-beau/cerebro) | ML model deployment pipeline |

## Quick Start

```bash
git clone https://github.com/nicolas-beau/ironclad.git
cd ironclad
pip install -r requirements.txt
make test
```

## Documentation

- [Deployment Guide](docs/deployment-guide.md)
- [SLSA Compliance](docs/slsa-compliance.md)
- [Security Policies](docs/security-policies.md)
- [Benchmarks](docs/benchmarks.md)

## License
Apache 2.0
