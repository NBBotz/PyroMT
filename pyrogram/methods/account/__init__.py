#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .get_account_ttl import GetAccountTTL
from .get_global_privacy_settings import GetGlobalPrivacySettings
from .get_privacy import GetPrivacy
from .set_account_ttl import SetAccountTTL
from .set_global_privacy_settings import SetGlobalPrivacySettings
from .set_inactive_session_ttl import SetInactiveSessionTTL
from .set_privacy import SetPrivacy


class Account(
    GetAccountTTL,
    GetGlobalPrivacySettings,
    GetPrivacy,
    SetAccountTTL,
    SetGlobalPrivacySettings,
    SetInactiveSessionTTL,
    SetPrivacy,
):
    pass
