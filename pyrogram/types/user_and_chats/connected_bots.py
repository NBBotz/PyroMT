#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import TYPE_CHECKING
from ..object import Object

if TYPE_CHECKING:
    import pyrogram


class ConnectedBots(Object):
    """Represents bots connected to a Business account.

    Parameters:
        bots (``list``):
            List of connected bot info objects.

        users (``list``):
            List of users associated with the connected bots.
    """

    def __init__(self, *, bots: list, users: list):
        super().__init__()
        self.bots = bots
        self.users = users

    @staticmethod
    def _parse(client: "pyrogram.Client", r) -> "ConnectedBots":
        users = {u.id: u for u in getattr(r, "users", [])}
        return ConnectedBots(
            bots=getattr(r, "connected_bots", []),
            users=list(users.values()),
        )
