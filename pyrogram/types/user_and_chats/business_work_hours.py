#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from ..object import Object


class BusinessWorkHours(Object):
    """Represents the working hours of a Telegram Business account.

    Parameters:
        timezone_id (``str``):
            IANA timezone identifier (e.g. ``"Asia/Kolkata"``).

        weekly_open (``list``):
            List of weekly open intervals as raw objects with
            ``start_minute`` and ``end_minute`` fields.

        open_now (``bool``):
            True if the business is currently marked as open.
    """

    def __init__(self, *, timezone_id: str, weekly_open: list, open_now: bool = False):
        super().__init__()
        self.timezone_id = timezone_id
        self.weekly_open = weekly_open
        self.open_now = open_now

    @staticmethod
    def _parse(wh) -> "BusinessWorkHours | None":
        if wh is None:
            return None
        return BusinessWorkHours(
            timezone_id=getattr(wh, "timezone_id", ""),
            weekly_open=getattr(wh, "weekly_open", []),
            open_now=getattr(wh, "open_now", False),
        )
