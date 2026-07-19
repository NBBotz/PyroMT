#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .close_forum_topic import CloseForumTopic
from .create_forum_topic import CreateForumTopic
from .delete_forum_topic import DeleteForumTopic
from .edit_forum_topic import EditForumTopic
from .get_forum_topic import GetForumTopic
from .get_forum_topic_icon_stickers import GetForumTopicIconStickers
from .get_forum_topics import GetForumTopics
from .hide_forum_topic import HideForumTopic
from .reopen_forum_topic import ReopenForumTopic
from .toggle_forum_topic_is_pinned import ToggleForumTopicIsPinned
from .unhide_forum_topic import UnhideForumTopic


class ChatTopics(
    CloseForumTopic,
    CreateForumTopic,
    DeleteForumTopic,
    EditForumTopic,
    GetForumTopic,
    GetForumTopicIconStickers,
    GetForumTopics,
    HideForumTopic,
    ReopenForumTopic,
    ToggleForumTopicIsPinned,
    UnhideForumTopic,
):
    pass
