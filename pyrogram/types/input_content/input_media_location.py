#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from typing import Optional, Union

from pyrogram import raw

from .input_media import InputMedia


class InputMediaLocation(InputMedia):
    """Represents a location to be sent.

    Parameters:
        latitude (``float``):
            Latitude of the location.

        longitude (``float``):
            Longitude of the location.

        accuracy_radius (``int``, *optional*):
            The estimated horizontal accuracy of the location, in meters as defined by the sender.

        address (``str``, *optional*):
            Textual description of the address (mandatory).

        live_period (``int``, *optional*):
            For live locations, the time relative to the message send date, for which the location can be updated, in seconds.

        heading (``int``, *optional*):
            For live locations, a direction in which the location moves, in degrees; 1-360.

        proximity_alert_radius (``int``, *optional*):
            For live locations, a maximum distance to another chat member for proximity alerts, in meters (0-100000).
    """

    def __init__(
        self,
        longitude: Optional[float] = None,
        latitude: Optional[float] = None,
        accuracy_radius: Optional[int] = None,
        address: Optional[str] = None,
        live_period: Optional[int] = None,
        heading: Optional[int] = None,
        proximity_alert_radius: Optional[int] = None,
    ):
        super().__init__()

        self.longitude = longitude
        self.latitude = latitude
        self.accuracy_radius = accuracy_radius
        self.address = address
        self.live_period = live_period
        self.heading = heading
        self.proximity_alert_radius = proximity_alert_radius

    async def write(
        self, **kwargs
    ) -> Union["raw.types.InputMediaGeoPoint", "raw.types.InputMediaGeoLive"]:
        if self.live_period is not None:
            return raw.types.InputMediaGeoLive(
                geo_point=raw.types.InputGeoPoint(
                    lat=self.latitude or 0,
                    long=self.longitude or 0,
                    accuracy_radius=self.accuracy_radius,
                ),
                heading=self.heading,
                period=self.live_period,
                proximity_notification_radius=self.proximity_alert_radius,
            )

        return raw.types.InputMediaGeoPoint(
            geo_point=raw.types.InputGeoPoint(
                lat=self.latitude or 0,
                long=self.longitude or 0,
                accuracy_radius=self.accuracy_radius,
            ),
        )

