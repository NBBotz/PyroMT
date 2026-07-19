#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .apply_boost import ApplyBoost
from .get_boost_status import GetBoostStatus
from .get_boosts import GetBoosts
from .get_boosts_list import GetBoostsList
from .get_boosts_status import GetBoostsStatus
from .get_my_boosts import GetMyBoosts
from .get_user_boosts import GetUserBoosts


class Premium(
    ApplyBoost,
    GetBoostStatus,
    GetBoosts,
    GetBoostsList,
    GetBoostsStatus,
    GetMyBoosts,
    GetUserBoosts,
):
    pass
