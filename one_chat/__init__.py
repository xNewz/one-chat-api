from typing import Any, Dict, List, Optional, Tuple, Union

from .one_chat import OneChat

__version__ = "0.5.0"

__all__ = [
    "OneChat",
    "__version__",
    "init",
    "send_message",
    "send_template",
    "send_file",
    "send_webview",
    "broadcast_message",
    "send_location",
    "send_sticker",
    "send_quickreply",
    "send_image_carousel",
    "fetch_friends_and_groups",
    "list_all_friends",
    "list_friend_ids",
    "list_all_groups",
    "list_group_ids",
]

ONE_CHAT_INSTANCE: Optional[OneChat] = None
DEFAULT_TO: Optional[str] = None
DEFAULT_BOT_ID: Optional[str] = None


def _get_client() -> OneChat:
    if ONE_CHAT_INSTANCE is None:
        raise RuntimeError(
            "OneChat is not initialized. Call init(authorization_token, to, bot_id) first."
        )
    return ONE_CHAT_INSTANCE


def _resolve_target(to: Optional[str], bot_id: Optional[str]) -> Tuple[str, str]:
    resolved_to = to or DEFAULT_TO
    resolved_bot_id = bot_id or DEFAULT_BOT_ID
    if not resolved_to or not resolved_bot_id:
        raise ValueError(
            "Both 'to' and 'bot_id' must be provided either during "
            "initialization or when calling this method."
        )
    return resolved_to, resolved_bot_id


def _resolve_bot_id(bot_id: Optional[str]) -> str:
    resolved_bot_id = bot_id or DEFAULT_BOT_ID
    if not resolved_bot_id:
        raise ValueError(
            "Bot ID must be provided either during initialization or when calling this method."
        )
    return resolved_bot_id


def init(
    authorization_token: str,
    to: Optional[str] = None,
    bot_id: Optional[str] = None,
) -> None:
    """Initialize a global OneChat instance and optional defaults.

    After calling, wrapper functions can use default `to` and `bot_id` values
    if not provided explicitly.
    """
    global ONE_CHAT_INSTANCE, DEFAULT_TO, DEFAULT_BOT_ID
    ONE_CHAT_INSTANCE = OneChat(authorization_token)
    DEFAULT_TO = to
    DEFAULT_BOT_ID = bot_id


def send_message(
    to: Optional[str] = None,
    bot_id: Optional[str] = None,
    message: Optional[str] = None,
    custom_notification: Optional[str] = None,
) -> Dict[str, Any]:
    """Send a text message using the initialized client.

    Falls back to defaults provided in :func:`init` when not specified.
    """
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_message(resolved_to, resolved_bot_id, message, custom_notification)


def send_template(
    to: Optional[str] = None,
    bot_id: Optional[str] = None,
    template: Optional[List[Dict[str, Any]]] = None,
    custom_notification: Optional[str] = None,
) -> Dict[str, Any]:
    """Send a template message via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_template(resolved_to, resolved_bot_id, template, custom_notification)


def send_file(
    to: Optional[str] = None,
    bot_id: Optional[str] = None,
    file_path: Optional[str] = None,
    custom_notification: Optional[str] = None,
) -> Dict[str, Any]:
    """Upload and send a file via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_file(resolved_to, resolved_bot_id, file_path, custom_notification)


def send_webview(
    to: Optional[str] = None,
    bot_id: Optional[str] = None,
    url: Optional[str] = None,
    custom_notification: Optional[str] = None,
) -> Dict[str, Any]:
    """Send a webview (URL) message via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_webview(resolved_to, resolved_bot_id, url, custom_notification)


def broadcast_message(
    bot_id: Optional[str] = None,
    to: Optional[Union[List[str], str]] = None,
    message: Optional[str] = None,
) -> Dict[str, Any]:
    """Broadcast a message to multiple recipients using the global client.

    Accepts a single One ID or a list; a single string will be normalized to list.
    """
    client = _get_client()

    resolved_to: Optional[List[str]]
    if to is None:
        resolved_to = [DEFAULT_TO] if isinstance(DEFAULT_TO, str) and DEFAULT_TO else None
    elif isinstance(to, str):
        resolved_to = [to]
    else:
        resolved_to = to

    resolved_bot_id = bot_id or DEFAULT_BOT_ID

    if not resolved_to or not resolved_bot_id:
        raise ValueError(
            "Both 'to' and 'bot_id' must be provided either during "
            "initialization or when calling this method."
        )

    return client.broadcast_message(resolved_bot_id, resolved_to, message)


def send_location(
    to: Optional[str] = None,
    bot_id: Optional[str] = None,
    latitude: Optional[Union[str, float]] = None,
    longitude: Optional[Union[str, float]] = None,
    address: Optional[str] = None,
    custom_notification: Optional[str] = None,
) -> Dict[str, Any]:
    """Send a location payload via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_location(
        resolved_to, resolved_bot_id, latitude, longitude, address, custom_notification
    )


def send_sticker(
    to: Optional[str] = None,
    bot_id: Optional[str] = None,
    sticker_id: Optional[str] = None,
    custom_notification: Optional[str] = None,
) -> Dict[str, Any]:
    """Send a sticker via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_sticker(resolved_to, resolved_bot_id, sticker_id, custom_notification)


def send_quickreply(
    to: Optional[str] = None,
    bot_id: Optional[str] = None,
    message: Optional[str] = None,
    quick_reply: Optional[List[Dict[str, Any]]] = None,
    custom_notification: Optional[str] = None,
) -> Dict[str, Any]:
    """Send a message with quick replies via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_quickreply(
        resolved_to, resolved_bot_id, message, quick_reply, custom_notification
    )


def send_image_carousel(
    to: Optional[str] = None,
    bot_id: Optional[str] = None,
    elements: Optional[List[Dict[str, Any]]] = None,
    custom_notification: Optional[str] = None,
) -> Dict[str, Any]:
    """Send an image carousel via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_image_carousel(resolved_to, resolved_bot_id, elements, custom_notification)


def fetch_friends_and_groups(bot_id: Optional[str] = None) -> Dict[str, Any]:
    """Fetch friends and groups for the bot using the global client."""
    client = _get_client()
    return client.fetch_friends_and_groups(_resolve_bot_id(bot_id))


def list_all_friends(bot_id: Optional[str] = None) -> List[Dict[str, Any]]:
    """Return full friend objects for the bot via the global client."""
    client = _get_client()
    return client.list_all_friends(_resolve_bot_id(bot_id))


def list_friend_ids(bot_id: Optional[str] = None) -> List[str]:
    """Return only friend One IDs for the bot via the global client."""
    client = _get_client()
    return client.list_friend_ids(_resolve_bot_id(bot_id))


def list_all_groups(bot_id: Optional[str] = None) -> List[Dict[str, Any]]:
    """Return full group objects for the bot via the global client."""
    client = _get_client()
    return client.list_all_groups(_resolve_bot_id(bot_id))


def list_group_ids(bot_id: Optional[str] = None) -> List[str]:
    """Return only group IDs for the bot via the global client."""
    client = _get_client()
    return client.list_group_ids(_resolve_bot_id(bot_id))
