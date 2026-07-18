#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from enum import auto

from .auto_name import AutoName


class GiftPurchaseOfferState(AutoName):
    """Gift purchase offer state enumeration used in :obj:`~pyrogram.types.UpgradedGiftPurchaseOffer`."""

    PENDING = auto()
    """The offer must be accepted or rejected"""

    ACCEPTED = auto()
    """The offer was accepted"""

    REJECTED = auto()
    """The offer was rejected"""

