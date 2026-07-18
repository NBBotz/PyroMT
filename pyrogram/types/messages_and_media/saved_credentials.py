#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from pyrogram import raw

from ..object import Object


class SavedCredentials(Object):
    """Contains information about saved payment credentials.

    Parameters:
        id (``str``):
            Unique identifier of the saved credentials.

        title (``str``):
            Title of the saved credentials.
    """
    def __init__(
        self,
        *,
        id: str,
        title: str
    ):
        super().__init__()

        self.id = id
        self.title = title

    @staticmethod
    def _parse(credential: "raw.base.PaymentSavedCredentials") -> "SavedCredentials":
        return SavedCredentials(
            id=credential.id,
            title=credential.title
        )

