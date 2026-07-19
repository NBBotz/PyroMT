#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from ..object import Object


class ShippingOptions(Object):
    """Represents a shipping option for an invoice.

    Parameters:
        id (``str``):
            Unique identifier for this shipping option.

        title (``str``):
            Option title.

        prices (``list``):
            List of price portions (each is a dict with ``label`` and ``amount``).
    """

    def __init__(self, *, id: str, title: str, prices: list):
        super().__init__()
        self.id = id
        self.title = title
        self.prices = prices

    def write(self):
        from pyrogram import raw
        return raw.types.ShippingOption(
            id=self.id,
            title=self.title,
            prices=[
                raw.types.LabeledPrice(label=p["label"], amount=p["amount"])
                for p in self.prices
            ]
        )
