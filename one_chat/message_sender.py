import os
import re
from typing import Any, Dict, List, Optional

import requests

from ._base import BaseClient


class MessageSender(BaseClient):
    """Low-level client for message-related endpoints.

    Handles sending text, templates, files, and webviews via OneChat message API.
    """

    ENDPOINT = "https://chat-api.one.th/message/api/v1/push_message"

    def __init__(
        self,
        authorization_token: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        """Create a MessageSender with the given token.

        Accepts tokens with or without the leading "Bearer ".
        """
        super().__init__(authorization_token, self.ENDPOINT, session=session)

    def send_message(
        self,
        to: str,
        bot_id: str,
        message: Optional[str],
        custom_notification: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Send a text message.

        Parameters:
        - to: Recipient One ID.
        - bot_id: Bot ID sending the message.
        - message: The message text.
        - custom_notification: Optional notification override.

        Returns a response dict from the OneChat API or a normalized error.
        """
        payload: Dict[str, Any] = {
            "to": to,
            "bot_id": bot_id,
            "type": "text",
            "message": message,
        }
        if custom_notification:
            payload["custom_notification"] = custom_notification

        return self._post_json(payload)

    def send_template(
        self,
        to: str,
        bot_id: str,
        template: Optional[List[Dict[str, Any]]],
        custom_notification: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Send a template message with elements payload.

        The `template` argument should follow the API's template format.
        """
        payload: Dict[str, Any] = {
            "to": to,
            "bot_id": bot_id,
            "type": "template",
            "elements": template,
        }
        if custom_notification:
            payload["custom_notification"] = custom_notification

        return self._post_json(payload)

    def send_file(
        self,
        to: str,
        bot_id: str,
        file_path: Optional[str],
        custom_notification: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Upload and send a file.

        Reads the file at `file_path` and sends it as multipart form data.
        """
        if not file_path:
            return {"status": "fail", "message": "file_path is required"}

        data: Dict[str, Any] = {
            "to": to,
            "bot_id": bot_id,
            "type": "file",
        }
        if custom_notification:
            data["custom_notification"] = custom_notification

        filename = os.path.basename(file_path)
        try:
            with open(file_path, "rb") as file:
                files = {"file": (filename, file)}
                return self._post_multipart(data, files)
        except OSError as e:
            return {"status": "fail", "message": f"Failed to open file: {e}"}

    def send_webview(
        self,
        to: str,
        bot_id: str,
        url: Optional[str],
        custom_notification: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Send a webview message containing a URL.

        Validates that the URL starts with http(s) before sending.
        """
        if not url or not re.match(r"^(http|https)://", url):
            return {
                "status": "fail",
                "message": "Please specify a protocol (http or https) in the URL.",
            }

        payload: Dict[str, Any] = {
            "to": to,
            "bot_id": bot_id,
            "type": "web",
            "url": url,
        }
        if custom_notification:
            payload["custom_notification"] = custom_notification

        return self._post_json(payload)
