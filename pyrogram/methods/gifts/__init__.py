#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .convert_gift import ConvertGift
from .get_user_gifts import GetUserGifts
from .save_gift import SaveGift


class Gifts(
    ConvertGift,
    GetUserGifts,
    SaveGift,
):
    pass
