#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from datetime import datetime
from typing import Optional
from ..object import Object


class CollectibleInfo(Object):
    """Information about a collectible item purchased at fragment.com.

    Parameters:
        purchase_date (:py:obj:`~datetime.datetime`):
            Date when the item was purchased.

        currency (``str``):
            Three-letter ISO 4217 currency code.

        amount (``int``):
            Price of the collectible in the smallest units of currency.

        crypto_currency (``str``):
            Cryptocurrency used for payment (e.g. ``"TON"``).

        crypto_amount (``int``):
            Price in the smallest units of crypto currency.

        url (``str``):
            URL of the Fragment page for this collectible.
    """

    def __init__(
        self,
        *,
        purchase_date: datetime,
        currency: str,
        amount: int,
        crypto_currency: str,
        crypto_amount: int,
        url: str,
    ):
        super().__init__()
        self.purchase_date = purchase_date
        self.currency = currency
        self.amount = amount
        self.crypto_currency = crypto_currency
        self.crypto_amount = crypto_amount
        self.url = url

    @staticmethod
    def _parse(r) -> "CollectibleInfo":
        from pyrogram import utils
        return CollectibleInfo(
            purchase_date=utils.timestamp_to_datetime(r.purchase_date),
            currency=r.currency,
            amount=r.amount,
            crypto_currency=r.crypto_currency,
            crypto_amount=r.crypto_amount,
            url=r.url,
        )


# Alias used internally by get_collectible_item_info
CollectibleItemInfo = CollectibleInfo
