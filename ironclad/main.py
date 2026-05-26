"""CLI entry point."""
import argparse, logging, sys
from .pipeline import BuildPipeline
from .signing import ArtifactSigner
from .verification import ArtifactVerifier
from .config import Config

def main():
    parser = argparse.ArgumentParser(description="Ironclad")
    parser.add_argument("--config", default="config/ironclad.yaml")
    parser.add_argument("command", choices=["build", "verify"])
    parser.add_argument("--source", default=".")
    args = parser.parse_args()
    config = Config(args.config).load()
    logging.basicConfig(level=logging.INFO)
    p = BuildPipeline(signer=ArtifactSigner(), verifier=ArtifactVerifier())
    if args.command == "build":
        r = p.build("latest", args.source)
        print(f"Build: {r.status.value} ({len(r.artifacts)} artifacts)")
if __name__ == "__main__": main()
