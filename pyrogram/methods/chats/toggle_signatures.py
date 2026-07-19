#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class ToggleSignatures:
    async def toggle_signatures(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        signatures_enabled: Optional[bool] = None,
        profiles_enabled: Optional[bool] = None,
    ) -> "types.Message":
        """Toggle channel signatures.

        .. include:: /_includes/usable-by/users.rst

        Parameters:

            signatures_enabled (bool, *optional*): Whether signatures are enabled


            profiles_enabled (bool): Whether profile signatures are enabled



        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.toggle_signatures(chat_id, ...)
        """

        r = await self.invoke(
            raw.functions.channels.toggleSignatures(
                
                signatures_enabled=signatures_enabled,
                profiles_enabled=profiles_enabled,
                channel=await self.resolve_peer(chat_id),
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
