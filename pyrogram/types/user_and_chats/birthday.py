#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Optional

from pyrogram import raw
from ..object import Object


class Birthday(Object):
    """Birthday information of a user.

    Parameters:
        day (``int``):
            Birthday day.

        month (``int``):
            Birthday month.

        year (``int``, *optional*):
            Birthday year.
    """

    def __init__(
        self,
        *,
        day: int,
        month: int,
        year: Optional[int] = None

    ):
        self.day = day
        self.month = month
        self.year = year

    @staticmethod
    def _parse(
        birthday: Optional["raw.types.Birthday"] = None
    ) -> Optional["Birthday"]:
        if not birthday:
            return

        return Birthday(
            day=birthday.day,
            month=birthday.month,
            year=getattr(birthday, "year", None)
        )

    def write(self):
        return raw.types.Birthday(
            day=self.day,
            month=self.month,
            year=self.year
        )

