#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class GetPollResults:
    async def get_poll_results(
        self: "pyrogram.Client",
        chat_id: Union[int, str] = None,
        msg_id: int = None,
    ) -> "types.Message":
        """Get poll results for a message.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (Union[int, str]): Chat where the poll message is
            msg_id (int): Message identifier (from the poll message)

        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.get_poll_results(...)
        """

        r = await self.invoke(
            raw.functions.messages.getPollResults(
                peer=await self.resolve_peer(peer),
                msg_id=msg_id,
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
