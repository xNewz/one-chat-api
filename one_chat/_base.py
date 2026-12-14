from typing import Any, Dict, Optional

import requests

DEFAULT_TIMEOUT = (5, 15)


class BaseClient:
    """Shared HTTP client base for OneChat API senders and managers."""

    def __init__(
        self,
        authorization_token: str,
        base_url: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        """Initialize with Bearer token (with or without leading 'Bearer ') and endpoint URL."""
        if authorization_token.startswith("Bearer "):
            authorization_token = authorization_token.replace("Bearer ", "", 1)
        self.authorization_token = authorization_token
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {self.authorization_token}",
            "Content-Type": "application/json",
        }
        self.session = session or requests.Session()

    def _post_json(
        self,
        payload: Dict[str, Any],
        url: Optional[str] = None,
        force_fail_status: bool = False,
    ) -> Dict[str, Any]:
        """Send a JSON POST request and return parsed JSON or a normalized error dict."""
        try:
            response = self.session.post(
                url or self.base_url,
                headers=self.headers,
                json=payload,
                timeout=DEFAULT_TIMEOUT,
            )
            if response.status_code == 200:
                return self._parse_json(response)
            return self._handle_error(response, force_fail_status=force_fail_status)
        except requests.exceptions.RequestException as e:
            return {"status": "fail", "message": f"Request failed: {e}"}

    def _post_multipart(
        self,
        data: Dict[str, Any],
        files: Dict[str, Any],
        url: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Send a multipart/form-data POST request and return parsed JSON or a normalized error."""
        headers = {k: v for k, v in self.headers.items() if k.lower() != "content-type"}
        try:
            response = self.session.post(
                url or self.base_url,
                headers=headers,
                data=data,
                files=files,
                timeout=DEFAULT_TIMEOUT,
            )
            if response.status_code == 200:
                return self._parse_json(response)
            return self._handle_error(response)
        except requests.exceptions.RequestException as e:
            return {"status": "fail", "message": f"Request failed: {e}"}

    def _parse_json(self, response: requests.Response) -> Dict[str, Any]:
        """Safely parse a JSON response body."""
        try:
            data = response.json()
            if isinstance(data, dict):
                return data
            return {"status": "fail", "message": "Invalid response from the server."}
        except ValueError:
            return {"status": "fail", "message": "Invalid response from the server."}

    def _handle_error(
        self,
        response: requests.Response,
        force_fail_status: bool = False,
    ) -> Dict[str, Any]:
        """Normalize API error responses to a consistent structure."""
        try:
            error_response = response.json()
            status = "fail" if force_fail_status else error_response.get("status", "fail")
            return {
                "status": status,
                "message": error_response.get("message", "Unknown error occurred."),
            }
        except ValueError:
            return {"status": "fail", "message": "Invalid response from the server."}
