#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class AllowBotSendMessage:
    async def allow_bot_send_message(
        self: "pyrogram.Client",
        bot: Optional[Union[int, str]] = None,
    ) -> "types.Message":
        """Allow a bot to send messages to the user.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            bot (Union[int, str], *optional*): Bot username or ID

        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.allow_bot_send_message(...)
        """

        r = await self.invoke(
            raw.functions.bots.allowSendMessage(
                bot=await self.resolve_peer(bot),
            )
        )

        for i in r.updates:
            if isinstance(i, (raw.types.UpdateNewMessage,
                              raw.types.UpdateNewChannelMessage,
                              raw.types.UpdateNewScheduledMessage)):
                return await types.Message._parse(
                    self, i.message,
                    {i.id: i for i in r.users},
                    {i.id: i for i in r.chats},
                    is_scheduled=isinstance(i, raw.types.UpdateNewScheduledMessage)
                )
