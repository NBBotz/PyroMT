#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Optional

from pyrogram import raw, types
import pyrogram

from ..object import Object


class ChatTheme(Object):
    """Describes a chat theme.

    Parameters:
        name (``str``, *optional*):
            Theme name.
            For themes based on an emoji.

        gift (:obj:`~pyrogram.types.Gift`, *optional*):
            Gift that was used to change the theme.
            For themes based on an upgraded gifts.
    """

    def __init__(self, *, name: Optional[str] = None, gift: Optional["types.Gift"] = None):
        super().__init__()

        self.name = name
        self.gift = gift

    @staticmethod
    async def _parse(client: "pyrogram.Client", theme: "raw.base.ChatTheme") -> "ChatTheme":
        if isinstance(theme, raw.types.ChatTheme):
            return ChatTheme(name=theme.emoticon)
        elif isinstance(theme, raw.types.ChatThemeUniqueGift):
            return ChatTheme(gift=await types.Gift._parse(client, theme.gift))

