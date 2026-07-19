#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

import pyrogram
from pyrogram import raw, types


class AnswerGuestQuery:
    async def answer_guest_query(
        self: "pyrogram.Client", guest_query_id: str, result: "types.InlineQueryResult"
    ):
        """Use this method to reply to a received guest message.

        .. include:: /_includes/usable-by/bots.rst

        Parameters:
            guest_query_id (``str``):
                Unique identifier for the answered query.

            result (:obj:`~pyrogram.types.InlineQueryResult`):
                A result for the guest query.

        Returns:
            :obj:`~pyrogram.types.SentGuestMessage`: On success, a :obj:`~pyrogram.types.SentGuestMessage` object is returned.

        Example:
            .. code-block:: python

                from pyrogram.types import InlineQueryResultArticle, InputTextMessageContent

                await app.answer_guest_query(
                    guest_query_id,
                    result=InlineQueryResultArticle(
                        "Title",
                        InputTextMessageContent("Message content")
                    ),
                )
        """
        r = await self.invoke(
            raw.functions.messages.SetBotGuestChatResult(
                query_id=int(guest_query_id),
                result=await result.write(self),
            )
        )

        return await types.SentGuestMessage._parse(r)

