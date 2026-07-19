#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .add_contact import AddContact
from .delete_contacts import DeleteContacts
from .get_blocked_message_senders import GetBlockedMessageSenders
from .get_contacts import GetContacts
from .get_contacts_count import GetContactsCount
from .import_contacts import ImportContacts
from .search_contacts import SearchContacts
from .set_contact_note import SetContactNote


class Contacts(
    AddContact,
    DeleteContacts,
    GetBlockedMessageSenders,
    GetContacts,
    GetContactsCount,
    ImportContacts,
    SearchContacts,
    SetContactNote,
):
    pass
