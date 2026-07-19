#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Callable, Optional, Union

import pyrogram
from pyrogram import raw

from .input_media import InputMedia


class InputMediaLink(InputMedia):
    """Represents an HTTP link to be sent.

    Parameters:
        url (``str``):
            HTTP URL of the link.
    """

    def __init__(
        self,
        url: str,
    ):
        super().__init__()

        self.url = url

    async def write(
        self,
        *,
        client: "pyrogram.Client",
        chat_id: Optional[Union[int, str]] = None,
        progress: Optional[Callable] = None,
        progress_args: tuple = (),
        **kwargs,
    ) -> "raw.base.InputMedia":
        return raw.types.InputMediaWebPage(url=self.url)

