#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from datetime import datetime

from pyrogram import raw, utils

from ..object import Object


class GiftUpgradePrice(Object):
    """Describes a price required to pay to upgrade a gift.

    Parameters:
        date (:py:obj:`~datetime.datetime`):
            Date when the price will be in effect.

        star_count (``int``):
            The amount of Telegram Stars required to pay to upgrade the gift.
    """

    def __init__(
        self,
        *,
        date: datetime,
        star_count: int
    ):
        super().__init__()

        self.date = date
        self.star_count = star_count

    @staticmethod
    def _parse(attr: "raw.base.StarGiftUpgradePrice") -> "GiftUpgradePrice":
        return GiftUpgradePrice(
            date=utils.timestamp_to_datetime(attr.date),
            star_count=attr.upgrade_stars
        )

