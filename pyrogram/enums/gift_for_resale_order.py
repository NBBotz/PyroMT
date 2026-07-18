#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from enum import auto
from .auto_name import AutoName


class GiftForResaleOrder(AutoName):
    """Ordering options for gifts listed for resale.

    Used in :meth:`~pyrogram.Client.search_gifts_for_resale`.
    """

    CHANGE_DATE = auto()
    "Sort by the date the price was last changed (newest first)."

    PRICE = auto()
    "Sort by price (lowest first)."

    NUMBER = auto()
    "Sort by gift number (lowest first)."
