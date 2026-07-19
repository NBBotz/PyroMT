#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from enum import auto
from .auto_name import AutoName


class PrivacyKey(AutoName):
    """Privacy setting key types.

    Used in :meth:`~pyrogram.Client.get_privacy` and :meth:`~pyrogram.Client.set_privacy`.
    """

    STATUS = auto()
    "Who can see your online status."

    CHAT_INVITE = auto()
    "Who can add you to group and channel chats."

    PHONE_CALL = auto()
    "Who can call you."

    PEER_TO_PEER_CALL = auto()
    "Who can use peer-to-peer connection for calls."

    FORWARDED_MESSAGES = auto()
    "Who can see the source of your forwarded messages."

    PHONE_NUMBER = auto()
    "Who can see your phone number."

    ADDED_BY_PHONE = auto()
    "Who can add you by your phone number."

    VOICE_MESSAGES = auto()
    "Who can send you voice messages (Premium)."

    PROFILE_PHOTO = auto()
    "Who can see your profile photo."

    BIRTHDAY = auto()
    "Who can see your birthday."

    GIFTS = auto()
    "Who can send you gifts."

    BIO = auto()
    "Who can see your bio."
