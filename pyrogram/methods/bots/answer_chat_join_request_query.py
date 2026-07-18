#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

import pyrogram
from pyrogram import enums, raw


class AnswerChatJoinRequestQuery:
    async def answer_chat_join_request_query(
        self: "pyrogram.Client",
        chat_join_request_query_id: str,
        result: "enums.ChatJoinRequestQueryResult",
    ) -> bool:
        """Use this method to process a received chat join request query.

        .. include:: /_includes/usable-by/bots.rst

        Parameters:
            chat_join_request_query_id (``str``):
                Unique identifier of the join request query.

            result (:obj:`~pyrogram.enums.ChatJoinRequestQueryResult`):
                Result of the query.

        Returns:
            ``bool``: On success True is returned.
        """
        return await self.invoke(
            raw.functions.bots.SetJoinChatResults(
                query_id=int(chat_join_request_query_id), result=result.value()
            )
        )

