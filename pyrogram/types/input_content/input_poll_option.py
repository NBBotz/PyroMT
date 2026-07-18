#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Optional, Union

import pyrogram
from pyrogram import raw, types

from ..object import Object


class InputPollOption(Object):
    """This object contains information about one answer option in a poll to be sent.

    Parameters:
        text (``str`` | :obj:`~pyrogram.enums.FormattedText`, *optional*):
            Option text, 1-100 characters.

        media (:obj:`~pyrogram.types.InputPollOptionMedia`, *optional*):
            Option media.
            Currently, can be only of the types Animation, Location, Photo, Sticker, Venue, or Video without caption.
    """

    def __init__(
        self,
        *,
        text: Union[str, "types.FormattedText"],
        media: Optional["types.InputPollOptionMedia"] = None,
    ):
        super().__init__()

        self.text = text
        self.media = media

    async def write(self, client: "pyrogram.Client") -> "raw.types.InputPollAnswer":
        if isinstance(self.text, str):
            self.text = types.FormattedText(text=self.text)

        return raw.types.InputPollAnswer(
            text=await self.text.write(client),
            media=await self.media.write(client=client) if self.media is not None else None,
        )

