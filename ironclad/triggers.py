"""Build triggers and webhook integration."""
import hashlib, hmac, logging, json
from typing import Callable, Dict, Optional

logger = logging.getLogger("ironclad.triggers")

class BuildTrigger:
    """Trigger builds on various events."""

    def __init__(self, secret: Optional[str] = None):
        self.secret = secret
        self.handlers: Dict[str, Callable] = {}

    def register(self, event: str, handler: Callable):
        self.handlers[event] = handler
        logger.info(f"Trigger registered: {event}")

    def on_github_push(self, payload: dict, signature: str) -> bool:
        if self.secret and not self._verify_github_sig(payload, signature):
            logger.error("GitHub signature verification failed")
            return False
        handler = self.handlers.get("github_push")
        if handler: handler(payload)
        return True

    def on_schedule(self, schedule: str, handler: Callable):
        self.handlers[f"schedule:{schedule}"] = handler

    def on_webhook(self, payload: dict, source: str) -> bool:
        handler = self.handlers.get(f"webhook:{source}")
        if handler: handler(payload)
        return handler is not None

    def _verify_github_sig(self, payload: dict, signature: str) -> bool:
        expected = hmac.new(self.secret.encode(), json.dumps(payload).encode(), hashlib.sha256).hexdigest()
        return hmac.compare_digest(f"sha256={expected}", signature)
