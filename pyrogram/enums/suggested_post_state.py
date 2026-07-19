#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from enum import auto

from .auto_name import AutoName


class SuggestedPostState(AutoName):
    """Suggested post state enumeration used in :obj:`~pyrogram.types.SuggestedPostInfo`."""

    PENDING = auto()
    """The post must be approved or declined."""

    APPROVED = auto()
    """The post was approved"""

    DECLINED = auto()
    """The post was declined"""

