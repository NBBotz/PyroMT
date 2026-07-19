#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from enum import auto
from .auto_name import AutoName


class StoriesPrivacyRules(AutoName):
    """Privacy rules for posting stories.

    Used in :meth:`~pyrogram.Client.post_story` and :meth:`~pyrogram.Client.copy_story`.
    """

    PUBLIC = auto()
    "Story is visible to everyone."

    CONTACTS = auto()
    "Story is visible to your contacts only."

    CLOSE_FRIENDS = auto()
    "Story is visible to your close friends list only."

    SELECTED_USERS = auto()
    "Story is visible to a specific list of users."
