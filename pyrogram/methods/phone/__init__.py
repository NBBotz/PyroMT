#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .create_video_chat import CreateVideoChat
from .discard_group_call import DiscardGroupCall
from .get_call_members import GetCallMembers
from .get_video_chat_rtmp_url import GetVideoChatRtmpUrl
from .invite_group_call_participants import InviteGroupCallParticipants
from .load_group_call_participants import LoadGroupCallParticipants


class Phone(
    CreateVideoChat,
    DiscardGroupCall,
    GetCallMembers,
    GetVideoChatRtmpUrl,
    InviteGroupCallParticipants,
    LoadGroupCallParticipants,
):
    pass
