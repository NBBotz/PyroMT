#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from pyrogram import raw

from .auto_name import AutoName


class MediaAreaType(AutoName):
    """Media area type enumeration used in :obj:`~pyrogram.types.MediaArea`."""

    POST = raw.types.MediaAreaChannelPost
    "Channel post."

    LOCATION = raw.types.MediaAreaGeoPoint
    "Location."

    REACTION = raw.types.MediaAreaSuggestedReaction
    "Reaction."

    URL = raw.types.MediaAreaUrl
    "URL."

    VENUE = raw.types.MediaAreaVenue
    "Venue."

    WEATHER = raw.types.MediaAreaWeather
    "Weather."

    GIFT = raw.types.MediaAreaStarGift
    "Gift."

    INPUT_POST = raw.types.InputMediaAreaChannelPost
    "Input channel post area."

    INPUT_VENUE = raw.types.InputMediaAreaVenue
    "Input venue area."

