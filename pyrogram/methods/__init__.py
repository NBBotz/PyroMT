#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .account import Account
from .advanced import Advanced
from .auth import Auth
from .bots import Bots
from .business import TelegramBusiness
from .chat_topics import ChatTopics
from .chats import Chats
from .contacts import Contacts
from .decorators import Decorators
from .folders import Folders
from .gifts import Gifts
from .invite_links import InviteLinks
from .messages import Messages
from .password import Password
from .payments import Payments
from .phone import Phone
from .premium import Premium
from .stickers import Stickers
from .stories import Stories
from .users import Users
from .utilities import Utilities


class Methods(
    Account,
    Decorators,
    Advanced,
    Auth,
    Bots,
    Chats,
    ChatTopics,
    Contacts,
    Folders,
    Gifts,
    InviteLinks,
    Messages,
    Password,
    Payments,
    Phone,
    Premium,
    Stickers,
    Stories,
    TelegramBusiness,
    Users,
    Utilities,
):
    pass
