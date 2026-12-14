from typing import Any, Dict, List, Optional

import requests

from ._base import BaseClient


class FriendAndGroupManager(BaseClient):
    """Fetch and extract friend/group information for a bot."""

    ENDPOINT = "https://chat-api.one.th/manage/api/v1/getlistroom"

    def __init__(
        self,
        authorization_token: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        """Initialize with Bearer token (with/without prefix)."""
        super().__init__(authorization_token, self.ENDPOINT, session=session)

    def fetch_friends_and_groups(self, bot_id: str) -> Dict[str, Any]:
        """Call the API to fetch friends and groups for the given `bot_id`."""
        payload: Dict[str, Any] = {"bot_id": bot_id}
        return self._post_json(payload)

    def list_all_friends(self, bot_id: str) -> List[Dict[str, Any]]:
        """Return friend objects under the 'list_friend' key, or an empty list."""
        response = self.fetch_friends_and_groups(bot_id)
        if response.get("status") == "success":
            friends = response.get("list_friend", [])
            return friends if isinstance(friends, list) else []
        return []

    def list_friend_ids(self, bot_id: str) -> List[str]:
        """Return only One IDs for all friends, or an empty list."""
        return [
            friend["one_id"]
            for friend in self.list_all_friends(bot_id)
            if isinstance(friend, dict) and "one_id" in friend
        ]

    def list_all_groups(self, bot_id: str) -> List[Dict[str, Any]]:
        """Return group objects under the 'list_group' key, or an empty list."""
        response = self.fetch_friends_and_groups(bot_id)
        if response.get("status") == "success":
            groups = response.get("list_group", [])
            return groups if isinstance(groups, list) else []
        return []

    def list_group_ids(self, bot_id: str) -> List[str]:
        """Return only group IDs for all groups, or an empty list."""
        return [
            group["group_id"]
            for group in self.list_all_groups(bot_id)
            if isinstance(group, dict) and "group_id" in group
        ]
