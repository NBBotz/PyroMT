#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Callable, Optional, Sequence, Union

import pyrogram
from pyrogram.filters import Filter


class OnError:
    def on_error(
        self: Optional[Union["OnError", Filter]] = None,
        exceptions: Optional[Union[Exception, Sequence[Exception]]] = None,
        filters: Optional[Filter] = None,
        group: int = 0,
    ) -> Callable:
        """Decorator for handling unexpected errors.

        This does the same thing as :meth:`~pyrogram.Client.add_handler` using the
        :obj:`~pyrogram.handlers.ErrorHandler`.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            exceptions (``Exception`` | List of ``Exception``, *optional*):
                An exception type or a sequence of exception types that this handler should handle.
                If None, the handler will catch any exception that is a subclass of ``Exception``.

            filters (:obj:`~pyrogram.filters`, *optional*):
                Pass one or more filters to allow only a subset of messages to be passed
                in your function.

            group (``int``, *optional*):
                The group identifier, defaults to 0.
        """

        def decorator(func: Callable) -> Callable:
            if isinstance(self, pyrogram.Client):
                self.add_handler(pyrogram.handlers.ErrorHandler(func, exceptions, filters), group)
            else:
                if not hasattr(func, "handlers"):
                    func.handlers = []

                func.handlers.append(
                    (pyrogram.handlers.ErrorHandler(func, exceptions, filters), group)
                )

            return func

        return decorator

