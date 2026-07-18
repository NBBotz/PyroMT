#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class ToggleSlowMode:
    async def toggle_slow_mode(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        seconds: int = 0,
    ) -> "types.Message":
        """Toggle slow mode in a supergroup.

        .. include:: /_includes/usable-by/users.rst

        Parameters:

            seconds (int, *optional*): Slow mode interval in seconds (0 to disable)



        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.toggle_slow_mode(chat_id, ...)
        """

        r = await self.invoke(
            raw.functions.channels.toggleSlowMode(
                
                channel=await self.resolve_peer(chat_id),
                seconds=seconds,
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
