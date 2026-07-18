#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .block_user import BlockUser
from .check_username import CheckUsername
from .delete_account import DeleteAccount
from .delete_profile_photos import DeleteProfilePhotos
from .get_chat_photos import GetChatPhotos
from .get_chat_photos_count import GetChatPhotosCount
from .get_common_chats import GetCommonChats
from .get_default_emoji_statuses import GetDefaultEmojiStatuses
from .get_me import GetMe
from .get_users import GetUsers
from .set_birthdate import SetBirthdate
from .set_emoji_status import SetEmojiStatus
from .set_personal_channel import SetPersonalChannel
from .set_personal_chat import SetPersonalChat
from .set_profile_photo import SetProfilePhoto
from .set_username import SetUsername
from .unblock_user import UnblockUser
from .update_birthday import UpdateBirthday
from .update_profile import UpdateProfile
from .update_status import UpdateStatus


class Users(
    BlockUser,
    CheckUsername,
    DeleteAccount,
    DeleteProfilePhotos,
    GetChatPhotos,
    GetChatPhotosCount,
    GetCommonChats,
    GetDefaultEmojiStatuses,
    GetMe,
    GetUsers,
    SetBirthdate,
    SetEmojiStatus,
    SetPersonalChannel,
    SetPersonalChat,
    SetProfilePhoto,
    SetUsername,
    UnblockUser,
    UpdateBirthday,
    UpdateProfile,
    UpdateStatus,
):
    pass
