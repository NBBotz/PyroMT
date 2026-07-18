#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class GetBotInfo:
    async def get_bot_info(
        self: "pyrogram.Client",
        bot: Optional[Union[int, str]] = None,
        lang_code: str = "en",
    ) -> "types.Message":
        """Get bot info (name, about, description).

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            bot (Union[int, str], *optional*): Bot username or ID
            lang_code (str, *optional*): Language code for localized info

        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.get_bot_info(...)
        """

        r = await self.invoke(
            raw.functions.bots.getBotInfo(
                bot=await self.resolve_peer(bot),
                lang_code=lang_code,
            )
        )

        return types.Message._parse(self, r)
