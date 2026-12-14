from typing import Any, Dict, Optional, Union

import requests

from ._base import BaseClient


class LocationSender(BaseClient):
    """Send location payloads via the message API."""

    ENDPOINT = "https://chat-api.one.th/message/api/v1/push_message"

    def __init__(
        self,
        authorization_token: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        """Initialize with Bearer token (with/without prefix)."""
        super().__init__(authorization_token, self.ENDPOINT, session=session)
        self.url = self.base_url

    def send_location(
        self,
        to: str,
        bot_id: str,
        latitude: Optional[Union[str, float]],
        longitude: Optional[Union[str, float]],
        address: Optional[str],
        custom_notification: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Send a location with latitude/longitude and optional address."""
        payload: Dict[str, Any] = {
            "to": to,
            "bot_id": bot_id,
            "type": "location",
            "latitude": latitude,
            "longitude": longitude,
            "address": address,
        }
        if custom_notification:
            payload["custom_notification"] = custom_notification

        return self._post_json(payload, url=self.url)
