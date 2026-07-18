#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union

import pyrogram
from pyrogram import raw, types


class GetManagedBotAccessSettings:
    async def get_managed_bot_access_settings(
        self: "pyrogram.Client",
        user_id: Union[int, str],
    ) -> "types.BotAccessSettings":
        """Use this method to get the access settings of a managed bot.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            user_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the managed bot whose access settings will be returned.

        Returns:
            :obj:`~pyrogram.types.BotAccessSettings`: On success, bot token is returned.
        """
        r = await self.invoke(
            raw.functions.bots.GetAccessSettings(
                bot=await self.resolve_peer(user_id),
            )
        )

        return types.BotAccessSettings._parse(self, r)

