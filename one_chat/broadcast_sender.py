from typing import Any, Dict, List, Optional

import requests

from ._base import BaseClient


class BroadcastSender(BaseClient):
    """Send broadcast messages to multiple recipients."""

    ENDPOINT = "https://chat-api.one.th/bc_msg/api/v1/broadcast_group"

    def __init__(
        self,
        authorization_token: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        """Initialize with Bearer token (with/without prefix)."""
        super().__init__(authorization_token, self.ENDPOINT, session=session)

    def broadcast_message(
        self,
        bot_id: str,
        to: List[str],
        message: Optional[str],
    ) -> Dict[str, Any]:
        """Broadcast a message to up to 100 user IDs in `to`.

        Returns the API response JSON or a normalized error.
        """
        if not isinstance(to, list):
            return {"status": "fail", "message": "parameter 'to' must be a list of user IDs."}

        if len(to) > 100:
            return {"status": "fail", "message": "parameter to out of range."}

        payload: Dict[str, Any] = {"bot_id": bot_id, "to": to, "message": message}
        return self._post_json(payload, force_fail_status=True)
