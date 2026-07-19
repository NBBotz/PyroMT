#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class EditFactCheck:
    async def edit_fact_check(
        self: "pyrogram.Client",
        peer: Optional[Union[int, str]] = None,
        msg_id: Optional[int] = None,
        text_with_entities: Optional[raw.types.TextWithEntities] = None,
    ) -> "types.Message":
        """Edit the fact-check on a message (channel admins only).

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            peer (Union[int, str], *optional*): Chat where the message is
            msg_id (int, *optional*): Message ID with the fact-check
            text_with_entities (raw.types.TextWithEntities): Fact-check content as TextWithEntities (text + entities)

        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.edit_fact_check(...)
        """

        r = await self.invoke(
            raw.functions.messages.editFactCheck(
                peer=await self.resolve_peer(peer),
                msg_id=msg_id,
                text=text_with_entities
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
