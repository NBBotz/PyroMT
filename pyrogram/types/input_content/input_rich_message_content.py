#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

import logging

import pyrogram
from pyrogram import raw, types

from .input_message_content import InputMessageContent

log = logging.getLogger(__name__)


class InputRichMessageContent(InputMessageContent):
    """Content of a rich message to be sent as the result of an inline query.

    Parameters:
        rich_message (:obj:`pyrogram.types.InputRichMessage`):
            The message to be sent.
    """

    def __init__(
        self,
        rich_message: "types.InputRichMessage",
    ):
        super().__init__()

        self.rich_message = rich_message

    async def write(self, client: "pyrogram.Client", reply_markup):
        return raw.types.InputBotInlineMessageRichMessage(
            rich_message=self.rich_message.write(),
            reply_markup=await reply_markup.write(client) if reply_markup else None,
        )

