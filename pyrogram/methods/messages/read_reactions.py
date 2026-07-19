#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw


class ReadReactions:
    async def read_reactions(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        topic_id: Optional[int] = None,
        saved_peer_id: Optional[Union[int, str]] = None,
    ) -> bool:
        """Mark a reaction in the chat as read.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.
                For your personal cloud (Saved Messages) you can simply use "me" or "self".
                For a contact that exists in your Telegram address book you can use his phone number (str).

            topic_id (``int``, *optional*):
                Mark as read only reactions to messages within the specified forum topic.
                By default, no topic is applied and all reactions marked as read.

        Returns:
            ``bool`` - On success, True is returned.

        Example:
            .. code-block:: python

                # Mark the chat reaction as read
                await app.read_reactions(chat_id)

                # Mark the chat reaction as read in specified topic
                await app.read_reactions(chat_id, topic_id)
        """
        r = await self.invoke(
            raw.functions.messages.ReadReactions(
                peer=await self.resolve_peer(chat_id),
                top_msg_id=topic_id,
                saved_peer_id=(
                    await self.resolve_peer(saved_peer_id)
                    if saved_peer_id
                    else None
                )
            )
        )

        return bool(r)

