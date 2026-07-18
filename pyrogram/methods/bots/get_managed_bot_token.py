#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union

import pyrogram
from pyrogram import raw


class GetManagedBotToken:
    async def get_managed_bot_token(
        self: "pyrogram.Client",
        user_id: Union[int, str],
    ) -> str:
        """Use this method to get the token of a managed bot.

        .. include:: /_includes/usable-by/bots.rst

        Parameters:
            user_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the managed bot whose token will be returned.

        Returns:
            ``str``: On success, bot token is returned.
        """
        r = await self.invoke(
            raw.functions.bots.ExportBotToken(
                bot=await self.resolve_peer(user_id),
                revoke=False
            )
        )

        return r.token

