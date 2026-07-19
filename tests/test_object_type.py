#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

import pickle
from datetime import datetime, timezone
from pyrogram import types


def test_restore_message_type():
    expected = types.Message(
        id=7736885,
        date=datetime.fromtimestamp(1647531900, tz=timezone.utc)
    )
    te = pickle.dumps(expected)
    actual = pickle.loads(te)

    assert expected == actual
