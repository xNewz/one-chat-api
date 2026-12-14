from typing import Any, Dict, List, Optional

import requests

from ._base import BaseClient


class QuickReplySender(BaseClient):
    """Send messages with quick-reply options."""

    ENDPOINT = "https://chat-api.one.th/message/api/v1/push_quickreply"

    def __init__(
        self,
        authorization_token: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        """Initialize with Bearer token (with/without prefix)."""
        super().__init__(authorization_token, self.ENDPOINT, session=session)

    def send_quickreply(
        self,
        to: str,
        bot_id: str,
        message: Optional[str],
        quick_reply: Optional[List[Dict[str, Any]]],
        custom_notification: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Send a message with a set of quick-reply buttons."""
        payload: Dict[str, Any] = {
            "to": to,
            "bot_id": bot_id,
            "message": message,
            "quick_reply": quick_reply,
        }
        if custom_notification:
            payload["custom_notification"] = custom_notification

        return self._post_json(payload)
