#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class CanBotSendMessage:
    async def can_bot_send_message(
        self: "pyrogram.Client",
        bot: Optional[Union[int, str]] = None,
    ) -> "types.Message":
        """Check if a bot can send messages to the user.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            bot (Union[int, str], *optional*): Bot username or ID

        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.can_bot_send_message(...)
        """

        r = await self.invoke(
            raw.functions.bots.canSendMessage(
                bot=await self.resolve_peer(bot),
            )
        )
