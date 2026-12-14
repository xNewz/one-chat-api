from typing import Any, Dict, List, Tuple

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

ONE_CHAT_INSTANCE: OneChat | None = None
DEFAULT_TO: str | None = None
DEFAULT_BOT_ID: str | None = None


def _get_client() -> OneChat:
    if ONE_CHAT_INSTANCE is None:
        raise RuntimeError(
            "OneChat is not initialized. Call init(authorization_token, to, bot_id) first."
        )
    return ONE_CHAT_INSTANCE


def _resolve_target(to: str | None, bot_id: str | None) -> Tuple[str, str]:
    resolved_to = to or DEFAULT_TO
    resolved_bot_id = bot_id or DEFAULT_BOT_ID
    if not resolved_to or not resolved_bot_id:
        raise ValueError(
            "Both 'to' and 'bot_id' must be provided either during "
            "initialization or when calling this method."
        )
    return resolved_to, resolved_bot_id


def _resolve_bot_id(bot_id: str | None) -> str:
    resolved_bot_id = bot_id or DEFAULT_BOT_ID
    if not resolved_bot_id:
        raise ValueError(
            "Bot ID must be provided either during initialization or when calling this method."
        )
    return resolved_bot_id


def init(
    authorization_token: str,
    to: str | None = None,
    bot_id: str | None = None,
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
    to: str | None = None,
    bot_id: str | None = None,
    message: str | None = None,
    custom_notification: str | None = None,
) -> Dict[str, Any]:
    """Send a text message using the initialized client.

    Falls back to defaults provided in :func:`init` when not specified.
    """
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_message(resolved_to, resolved_bot_id, message, custom_notification)


def send_template(
    to: str | None = None,
    bot_id: str | None = None,
    template: List[Dict[str, Any]] | None = None,
    custom_notification: str | None = None,
) -> Dict[str, Any]:
    """Send a template message via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_template(resolved_to, resolved_bot_id, template, custom_notification)


def send_file(
    to: str | None = None,
    bot_id: str | None = None,
    file_path: str | None = None,
    custom_notification: str | None = None,
) -> Dict[str, Any]:
    """Upload and send a file via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_file(resolved_to, resolved_bot_id, file_path, custom_notification)


def send_webview(
    to: str | None = None,
    bot_id: str | None = None,
    url: str | None = None,
    custom_notification: str | None = None,
) -> Dict[str, Any]:
    """Send a webview (URL) message via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_webview(resolved_to, resolved_bot_id, url, custom_notification)


def broadcast_message(
    bot_id: str | None = None,
    to: List[str] | str | None = None,
    message: str | None = None,
) -> Dict[str, Any]:
    """Broadcast a message to multiple recipients using the global client.

    Accepts a single One ID or a list; a single string will be normalized to list.
    """
    client = _get_client()

    resolved_to: List[str] | None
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
    to: str | None = None,
    bot_id: str | None = None,
    latitude: str | float | None = None,
    longitude: str | float | None = None,
    address: str | None = None,
    custom_notification: str | None = None,
) -> Dict[str, Any]:
    """Send a location payload via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_location(
        resolved_to, resolved_bot_id, latitude, longitude, address, custom_notification
    )


def send_sticker(
    to: str | None = None,
    bot_id: str | None = None,
    sticker_id: str | None = None,
    custom_notification: str | None = None,
) -> Dict[str, Any]:
    """Send a sticker via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_sticker(resolved_to, resolved_bot_id, sticker_id, custom_notification)


def send_quickreply(
    to: str | None = None,
    bot_id: str | None = None,
    message: str | None = None,
    quick_reply: List[Dict[str, Any]] | None = None,
    custom_notification: str | None = None,
) -> Dict[str, Any]:
    """Send a message with quick replies via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_quickreply(
        resolved_to, resolved_bot_id, message, quick_reply, custom_notification
    )


def send_image_carousel(
    to: str | None = None,
    bot_id: str | None = None,
    elements: List[Dict[str, Any]] | None = None,
    custom_notification: str | None = None,
) -> Dict[str, Any]:
    """Send an image carousel via the global client."""
    client = _get_client()
    resolved_to, resolved_bot_id = _resolve_target(to, bot_id)
    return client.send_image_carousel(resolved_to, resolved_bot_id, elements, custom_notification)


def fetch_friends_and_groups(bot_id: str | None = None) -> Dict[str, Any]:
    """Fetch friends and groups for the bot using the global client."""
    client = _get_client()
    return client.fetch_friends_and_groups(_resolve_bot_id(bot_id))


def list_all_friends(bot_id: str | None = None) -> List[Dict[str, Any]]:
    """Return full friend objects for the bot via the global client."""
    client = _get_client()
    return client.list_all_friends(_resolve_bot_id(bot_id))


def list_friend_ids(bot_id: str | None = None) -> List[str]:
    """Return only friend One IDs for the bot via the global client."""
    client = _get_client()
    return client.list_friend_ids(_resolve_bot_id(bot_id))


def list_all_groups(bot_id: str | None = None) -> List[Dict[str, Any]]:
    """Return full group objects for the bot via the global client."""
    client = _get_client()
    return client.list_all_groups(_resolve_bot_id(bot_id))


def list_group_ids(bot_id: str | None = None) -> List[str]:
    """Return only group IDs for the bot via the global client."""
    client = _get_client()
    return client.list_group_ids(_resolve_bot_id(bot_id))
