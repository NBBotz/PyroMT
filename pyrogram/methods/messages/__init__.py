#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .add_checklist_tasks import AddChecklistTasks
from .add_paid_message_reaction import AddPaidMessageReaction
from .add_poll_option import AddPollOption
from .add_to_gifs import AddToGifs
from .approve_suggested_post import ApproveSuggestedPost
from .compose_text_with_ai import ComposeTextWithAI
from .copy_media_group import CopyMediaGroup
from .copy_message import CopyMessage
from .count_public_messages_by_tag import CountPublicMessagesByTag
from .decline_suggested_post import DeclineSuggestedPost
from .delete_chat_history import DeleteChatHistory
from .delete_direct_messages_chat_topic_history import DeleteDirectMessagesChatTopicHistory
from .delete_messages import DeleteMessages
from .delete_poll_option import DeletePollOption
from .delete_scheduled_messages import DeleteScheduledMessages
from .download_media import DownloadMedia
from .edit_cached_media import EditCachedMedia
from .edit_fact_check import EditFactCheck
from .edit_inline_caption import EditInlineCaption
from .edit_inline_media import EditInlineMedia
from .edit_inline_reply_markup import EditInlineReplyMarkup
from .edit_inline_text import EditInlineText
from .edit_message_caption import EditMessageCaption
from .edit_message_checklist import EditMessageChecklist
from .edit_message_media import EditMessageMedia
from .edit_message_reply_markup import EditMessageReplyMarkup
from .edit_message_text import EditMessageText
from .fix_text_with_ai import FixTextWithAI
from .forward_media_group import ForwardMediaGroup
from .forward_messages import ForwardMessages
from .get_available_effects import GetAvailableEffects
from .get_chat_history import GetChatHistory
from .get_chat_history_count import GetChatHistoryCount
from .get_chat_sponsored_messages import GetChatSponsoredMessages
from .get_custom_emoji_stickers import GetCustomEmojiStickers
from .get_direct_messages_chat_topic_history import GetDirectMessagesChatTopicHistory
from .get_discussion_message import GetDiscussionMessage
from .get_discussion_replies import GetDiscussionReplies
from .get_discussion_replies_count import GetDiscussionRepliesCount
from .get_main_web_app import GetMainWebApp
from .get_media_group import GetMediaGroup
from .get_messages import GetMessages
from .get_poll_results import GetPollResults
from .get_scheduled_messages import GetScheduledMessages
from .get_stickers import GetStickers
from .get_user_personal_chat_messages import GetUserPersonalChatMessages
from .get_web_app_link_url import GetWebAppLinkUrl
from .get_web_app_url import GetWebAppUrl
from .mark_checklist_tasks_as_done import MarkChecklistTasksAsDone
from .open_web_app import OpenWebApp
from .read_chat_history import ReadChatHistory
from .read_mentions import ReadMentions
from .read_reactions import ReadReactions
from .retract_vote import RetractVote
from .search_global import SearchGlobal
from .search_global_count import SearchGlobalCount
from .search_messages import SearchMessages
from .search_messages_count import SearchMessagesCount
from .search_public_messages_by_tag import SearchPublicMessagesByTag
from .send_animation import SendAnimation
from .send_audio import SendAudio
from .send_cached_media import SendCachedMedia
from .send_chat_action import SendChatAction
from .send_checklist import SendChecklist
from .send_contact import SendContact
from .send_dice import SendDice
from .send_document import SendDocument
from .send_location import SendLocation
from .send_media_group import SendMediaGroup
from .send_message import SendMessage
from .send_paid_media import SendPaidMedia
from .send_photo import SendPhoto
from .send_poll import SendPoll
from .send_reaction import SendReaction
from .send_scheduled_messages import SendScheduledMessages
from .send_screenshot_notification import SendScreenshotNotification
from .send_sticker import SendSticker
from .send_venue import SendVenue
from .send_video import SendVideo
from .send_video_note import SendVideoNote
from .send_voice import SendVoice
from .set_reaction import SetReaction
from .stop_poll import StopPoll
from .stream_media import StreamMedia
from .summarize_text import SummarizeText
from .translate_text import TranslateText
from .view_messages import ViewMessages
from .vote_poll import VotePoll


class Messages(
    AddChecklistTasks,
    AddPaidMessageReaction,
    AddPollOption,
    AddToGifs,
    ApproveSuggestedPost,
    ComposeTextWithAI,
    CopyMediaGroup,
    CopyMessage,
    CountPublicMessagesByTag,
    DeclineSuggestedPost,
    DeleteChatHistory,
    DeleteDirectMessagesChatTopicHistory,
    DeleteMessages,
    DeletePollOption,
    DeleteScheduledMessages,
    DownloadMedia,
    EditCachedMedia,
    EditFactCheck,
    EditInlineCaption,
    EditInlineMedia,
    EditInlineReplyMarkup,
    EditInlineText,
    EditMessageCaption,
    EditMessageChecklist,
    EditMessageMedia,
    EditMessageReplyMarkup,
    EditMessageText,
    FixTextWithAI,
    ForwardMediaGroup,
    ForwardMessages,
    GetAvailableEffects,
    GetChatHistory,
    GetChatHistoryCount,
    GetChatSponsoredMessages,
    GetCustomEmojiStickers,
    GetDirectMessagesChatTopicHistory,
    GetDiscussionMessage,
    GetDiscussionReplies,
    GetDiscussionRepliesCount,
    GetMainWebApp,
    GetMediaGroup,
    GetMessages,
    GetPollResults,
    GetScheduledMessages,
    GetStickers,
    GetUserPersonalChatMessages,
    GetWebAppLinkUrl,
    GetWebAppUrl,
    MarkChecklistTasksAsDone,
    OpenWebApp,
    ReadChatHistory,
    ReadMentions,
    ReadReactions,
    RetractVote,
    SearchGlobal,
    SearchGlobalCount,
    SearchMessages,
    SearchMessagesCount,
    SearchPublicMessagesByTag,
    SendAnimation,
    SendAudio,
    SendCachedMedia,
    SendChatAction,
    SendChecklist,
    SendContact,
    SendDice,
    SendDocument,
    SendLocation,
    SendMediaGroup,
    SendMessage,
    SendPaidMedia,
    SendPhoto,
    SendPoll,
    SendReaction,
    SendScheduledMessages,
    SendScreenshotNotification,
    SendSticker,
    SendVenue,
    SendVideo,
    SendVideoNote,
    SendVoice,
    SetReaction,
    StopPoll,
    StreamMedia,
    SummarizeText,
    TranslateText,
    ViewMessages,
    VotePoll,
):
    pass
