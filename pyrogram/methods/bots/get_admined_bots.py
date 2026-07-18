#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Union, Optional

import pyrogram
from pyrogram import raw
from pyrogram import types


class GetAdminedBots:
    async def get_admined_bots(
        self: "pyrogram.Client",
    ) -> "types.Message":
        """Get a list of bots you administrate.

        .. include:: /_includes/usable-by/users.rst

        Returns:
            :obj:`~pyrogram.types.Message`

        Example:
            .. code-block:: python

                await app.get_admined_bots(...)
        """

        r = await self.invoke(
            raw.functions.bots.getAdminedBots(

            )
        )

        return types.List(
            types.User._parse(self, x) for x in r
        )
