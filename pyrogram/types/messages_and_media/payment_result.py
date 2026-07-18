#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Optional

import pyrogram
from pyrogram import raw
from ..object import Object


class PaymentResult(Object):
    """Contains the result of a payment request.

    Parameters:
        success (``bool``):
            True if the payment was successful.

        verification_url (``str``, *optional*):
            URL for additional payment verification (if required).
    """

    def __init__(self, *, success: bool, verification_url: Optional[str] = None):
        super().__init__()
        self.success = success
        self.verification_url = verification_url

    @staticmethod
    def _parse(r) -> "PaymentResult":
        if isinstance(r, raw.types.payments.PaymentVerificationNeeded):
            return PaymentResult(success=False, verification_url=r.url)
        return PaymentResult(success=True)
