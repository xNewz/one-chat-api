from typing import Any, Dict, Optional

import requests

from ._base import BaseClient


class StickerSender(BaseClient):
    """Send stickers via the message API."""

    ENDPOINT = "https://chat-api.one.th/message/api/v1/push_message"

    def __init__(
        self,
        authorization_token: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        """Initialize with Bearer token (with/without prefix)."""
        super().__init__(authorization_token, self.ENDPOINT, session=session)
        self.api_url = self.base_url

    def send_sticker(
        self,
        to: str,
        bot_id: str,
        sticker_id: Optional[str],
        custom_notification: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Send a sticker by `sticker_id` to the recipient `to`."""
        payload: Dict[str, Any] = {
            "to": to,
            "bot_id": bot_id,
            "type": "sticker",
            "sticker_id": sticker_id,
        }
        if custom_notification:
            payload["custom_notification"] = custom_notification

        return self._post_json(payload, url=self.api_url)
