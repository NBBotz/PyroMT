#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from enum import auto

from .auto_name import AutoName


class GiftType(AutoName):
    """Gift type enumeration used in :obj:`~pyrogram.types.Gift`."""

    REGULAR = auto()
    "Gift is a regular gift"

    UPGRADED = auto()
    "Gift is an upgraded gift"

