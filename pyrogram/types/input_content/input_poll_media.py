#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import TYPE_CHECKING, BinaryIO, List, Optional, Union

from ..messages_and_media import MessageEntity
from .input_media import InputMedia

if TYPE_CHECKING:
    from pyrogram import raw


class InputPollMedia(InputMedia):
    """Content of a media message to be sent.

    It should be one of:

    - :obj:`~pyrogram.types.InputMediaAnimation`
    - :obj:`~pyrogram.types.InputMediaAudio`
    - :obj:`~pyrogram.types.InputMediaDocument`
    - :obj:`~pyrogram.types.InputMediaLivePhoto`
    - :obj:`~pyrogram.types.InputMediaLocation`
    - :obj:`~pyrogram.types.InputMediaPhoto`
    - :obj:`~pyrogram.types.InputMediaVenue`
    - :obj:`~pyrogram.types.InputMediaVideo`
    """

    def __init__(
        self,
        media: Optional[Union[str, BinaryIO]] = None,
        caption: str = "",
        parse_mode: Optional[str] = None,
        caption_entities: Optional[List[MessageEntity]] = None,
    ):
        super().__init__()

        self.media = media
        self.caption = caption
        self.parse_mode = parse_mode
        self.caption_entities = caption_entities

    async def write(self, **kwargs) -> "raw.base.InputMedia":
        raise NotImplementedError

