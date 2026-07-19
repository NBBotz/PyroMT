#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class RestrictSponsoredMessages:
    async def restrict_sponsored_messages(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        restricted: Optional[bool] = None,
    ) -> "types.Message":
        """Restrict sponsored messages in a channel.

        .. include:: /_includes/usable-by/users.rst

        Parameters:

            restricted (bool, *optional*): Whether sponsored messages are restricted



        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.restrict_sponsored_messages(chat_id, ...)
        """

        r = await self.invoke(
            raw.functions.channels.restrictSponsoredMessages(
                
                channel=await self.resolve_peer(chat_id),
                restricted=restricted,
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
