#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .add_chat_members import AddChatMembers
from .add_profile_audio import AddProfileAudio
from .archive_chats import ArchiveChats
from .ban_chat_member import BanChatMember
from .create_channel import CreateChannel
from .create_folder import CreateFolder
from .create_folder_invite_link import CreateFolderInviteLink
from .create_group import CreateGroup
from .create_supergroup import CreateSupergroup
from .delete_all_message_reactions import DeleteAllMessageReactions
from .delete_channel import DeleteChannel
from .delete_chat_photo import DeleteChatPhoto
from .delete_folder import DeleteFolder
from .delete_folder_invite_link import DeleteFolderInviteLink
from .delete_message_reaction import DeleteMessageReaction
from .delete_supergroup import DeleteSupergroup
from .delete_user_history import DeleteUserHistory
from .edit_folder import EditFolder
from .edit_folder_invite_link import EditFolderInviteLink
from .get_chat import GetChat
from .get_chat_audios import GetChatAudios
from .get_chat_audios_count import GetChatAudiosCount
from .get_chat_event_log import GetChatEventLog
from .get_chat_member import GetChatMember
from .get_chat_members import GetChatMembers
from .get_chat_members_count import GetChatMembersCount
from .get_chat_online_count import GetChatOnlineCount
from .get_chat_settings import GetChatSettings
from .get_chats_for_folder_invite_link import GetChatsForFolderInviteLink
from .get_created_chats import GetCreatedChats
from .get_dialogs import GetDialogs
from .get_dialogs_count import GetDialogsCount
from .get_direct_messages_topics import GetDirectMessagesTopics
from .get_direct_messages_topics_by_id import GetDirectMessagesTopicsByID
from .get_folder_invite_links import GetFolderInviteLinks
from .get_folders import GetFolders
from .get_forum_topics_by_id import GetForumTopicsByID
from .get_nearby_chats import GetNearbyChats
from .get_personal_channels import GetPersonalChannels
from .get_send_as_chats import GetSendAsChats
from .get_similar_channels import GetSimilarChannels
from .get_suitable_discussion_chats import GetSuitableDiscussionChats
from .get_top_chats import GetTopChats
from .join_chat import JoinChat
from .join_folder import JoinFolder
from .leave_chat import LeaveChat
from .leave_folder import LeaveFolder
from .mark_chat_unread import MarkChatUnread
from .pin_chat_message import PinChatMessage
from .promote_chat_member import PromoteChatMember
from .remove_profile_audio import RemoveProfileAudio
from .restrict_chat_member import RestrictChatMember
from .restrict_sponsored_messages import RestrictSponsoredMessages
from .search_chats import SearchChats
from .set_administrator_title import SetAdministratorTitle
from .set_chat_description import SetChatDescription
from .set_chat_direct_messages_group import SetChatDirectMessagesGroup
from .set_chat_message_auto_delete_time import SetChatMessageAutoDeleteTime
from .set_chat_permissions import SetChatPermissions
from .set_chat_photo import SetChatPhoto
from .set_chat_protected_content import SetChatProtectedContent
from .set_chat_title import SetChatTitle
from .set_chat_username import SetChatUsername
from .set_profile_audio_position import SetProfileAudioPosition
from .set_send_as_chat import SetSendAsChat
from .set_slow_mode import SetSlowMode
from .toggle_anti_spam import ToggleAntiSpam
from .toggle_auto_translation import ToggleAutoTranslation
from .toggle_forum import ToggleForum
from .toggle_join_to_send import ToggleJoinToSend
from .toggle_participants_hidden import ToggleParticipantsHidden
from .toggle_pre_history_hidden import TogglePreHistoryHidden
from .toggle_signatures import ToggleSignatures
from .toggle_slow_mode import ToggleSlowMode
from .toggle_view_forum_as_messages import ToggleViewForumAsMessages
from .transfer_chat_ownership import TransferChatOwnership
from .unarchive_chats import UnarchiveChats
from .unban_chat_member import UnbanChatMember
from .unpin_all_chat_messages import UnpinAllChatMessages
from .unpin_chat_message import UnpinChatMessage
from .update_channel_color import UpdateChannelColor


class Chats(
    AddChatMembers,
    AddProfileAudio,
    ArchiveChats,
    BanChatMember,
    CreateChannel,
    CreateFolder,
    CreateFolderInviteLink,
    CreateGroup,
    CreateSupergroup,
    DeleteAllMessageReactions,
    DeleteChannel,
    DeleteChatPhoto,
    DeleteFolder,
    DeleteFolderInviteLink,
    DeleteMessageReaction,
    DeleteSupergroup,
    DeleteUserHistory,
    EditFolder,
    EditFolderInviteLink,
    GetChat,
    GetChatAudios,
    GetChatAudiosCount,
    GetChatEventLog,
    GetChatMember,
    GetChatMembers,
    GetChatMembersCount,
    GetChatOnlineCount,
    GetChatSettings,
    GetChatsForFolderInviteLink,
    GetCreatedChats,
    GetDialogs,
    GetDialogsCount,
    GetDirectMessagesTopics,
    GetDirectMessagesTopicsByID,
    GetFolderInviteLinks,
    GetFolders,
    GetForumTopicsByID,
    GetNearbyChats,
    GetPersonalChannels,
    GetSendAsChats,
    GetSimilarChannels,
    GetSuitableDiscussionChats,
    GetTopChats,
    JoinChat,
    JoinFolder,
    LeaveChat,
    LeaveFolder,
    MarkChatUnread,
    PinChatMessage,
    PromoteChatMember,
    RemoveProfileAudio,
    RestrictChatMember,
    RestrictSponsoredMessages,
    SearchChats,
    SetAdministratorTitle,
    SetChatDescription,
    SetChatDirectMessagesGroup,
    SetChatMessageAutoDeleteTime,
    SetChatPermissions,
    SetChatPhoto,
    SetChatProtectedContent,
    SetChatTitle,
    SetChatUsername,
    SetProfileAudioPosition,
    SetSendAsChat,
    SetSlowMode,
    ToggleAntiSpam,
    ToggleAutoTranslation,
    ToggleForum,
    ToggleJoinToSend,
    ToggleParticipantsHidden,
    TogglePreHistoryHidden,
    ToggleSignatures,
    ToggleSlowMode,
    ToggleViewForumAsMessages,
    TransferChatOwnership,
    UnarchiveChats,
    UnbanChatMember,
    UnpinAllChatMessages,
    UnpinChatMessage,
    UpdateChannelColor,
):
    pass
