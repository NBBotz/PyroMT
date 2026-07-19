#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class SummarizeText:
    async def summarize_text(
        self: "pyrogram.Client",
        peer: Optional[Union[int, str]] = None,
        id: Optional[int] = None,
        to_lang: Optional[str] = None,
        tone: Optional[str] = None,
    ) -> "raw.types.TextWithEntities":
        """Summarize text content using AI.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            peer (Union[int, str], *optional*): Chat from which to get the source message
            id (int, *optional*): Message ID to summarize
            to_lang (str, *optional*): Target language for the summary
            tone (str, *optional*): AI summary tone preset

        Returns:
            :obj:`~pyrogram.raw.types.TextWithEntities`

        Example:
            .. code-block:: python

                await app.summarize_text(...)
        """

        r = await self.invoke(
            raw.functions.messages.summarizeText(
                peer=await self.resolve_peer(peer),
                id=id,
                to_lang=to_lang,
                tone=tone,
            )
        )
