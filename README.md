# ⚙️ Ironclad

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

Secure build pipeline and deployment for Obsidian Labs.

## Features
- Hermetic builds
- Cosign signing
- SLSA Level 3 attestation
- Auto-rollback
- Container scanning

## Ecosystem

| Component | Integration |
|-----------|-------------|
| [obsidian-labs](https://github.com/nicolas-beau/obsidian-labs) | Architecture |
| [phantom-veil](https://github.com/nicolas-beau/phantom-veil) | Encrypted storage |
| [specter-net](https://github.com/nicolas-beau/specter-net) | Runtime monitoring |
| [cerebro](https://github.com/nicolas-beau/cerebro) | ML deployment |

## Quick Start
```bash
git clone https://github.com/nicolas-beau/ironclad.git
cd ironclad
pip install -r requirements.txt
make test
```

## License
Apache 2.0
