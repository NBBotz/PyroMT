#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from pyrogram import raw
from .auto_name import AutoName


class GiftAttributeType(AutoName):
    """Star gift attribute type enumeration used in :obj:`~pyrogram.types.GiftAttribute`."""

    MODEL = raw.types.StarGiftAttributeModel
    "Model attribute"

    SYMBOL = raw.types.StarGiftAttributePattern
    "Symbol attribute"

    BACKDROP = raw.types.StarGiftAttributeBackdrop
    "Backdrop attribute"

    ORIGINAL_DETAILS = raw.types.StarGiftAttributeOriginalDetails
    "Original details attribute"

