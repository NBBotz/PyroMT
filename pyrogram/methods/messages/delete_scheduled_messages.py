#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, List, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class DeleteScheduledMessages:
    async def delete_scheduled_messages(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        id: Optional[List[int]] = None,
    ) -> "types.Message":
        """Delete scheduled messages.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:

            id (List[int], *optional*): List of message IDs to delete



        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.delete_scheduled_messages(chat_id, ...)
        """

        r = await self.invoke(
            raw.functions.messages.deleteScheduledMessages(
                
                peer=await self.resolve_peer(chat_id),
                id=id,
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
