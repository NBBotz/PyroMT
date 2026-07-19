#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from pyrogram import raw

from .auto_name import AutoName


class ChatJoinRequestQueryResult(AutoName):
    """Media area type enumeration used in :meth:`~pyrogram.Client.answer_chat_join_request_query`."""

    APPROVE = raw.types.JoinChatBotResultApproved
    "Allow the user to join the chat."

    DECLINE = raw.types.JoinChatBotResultDeclined
    "Disallow the user to join the chat."

    QUEUE = raw.types.JoinChatBotResultQueued
    "Leave the decision to other administrators."

    WEB_VIEW = raw.types.JoinChatBotResultWebView
    "Open a webview for the user."

