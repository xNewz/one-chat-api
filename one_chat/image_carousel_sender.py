from typing import Any, Dict, List, Optional

import requests

from ._base import BaseClient


class ImageCarouselSender(BaseClient):
    """Send image carousel messages."""

    ENDPOINT = "https://chat-api.one.th/bot-message/api/v1/image-carousel"

    def __init__(
        self,
        authorization_token: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        """Initialize with Bearer token (with/without prefix)."""
        super().__init__(authorization_token, self.ENDPOINT, session=session)

    def send_image_carousel(
        self,
        to: str,
        bot_id: str,
        elements: Optional[List[Dict[str, Any]]],
        custom_notification: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Send an image carousel defined by `elements` to the recipient."""
        payload: Dict[str, Any] = {"to": to, "bot_id": bot_id, "elements": elements}
        if custom_notification:
            payload["custom_notification"] = custom_notification

        return self._post_json(payload)
