##########################################################
# Local Time Module
##########################################################

import time
from datetime import datetime, timedelta
import pytz
from tzlocal import get_localzone
from typing import Optional


class LocalTimeModule():
    """
    A module to display the local time with timezone support.
    """

    def __init__(self, config: dict):
        """
        config: {
            "timezone": Optional[str],  # Timezone string, e.g., "America/New_York"
            "format": Optional[str],    # Time format string, e.g., "%Y-%m-%d %H:%M:%S"
            "offset_hours": Optional[int],  # Hours to offset from local time
            "offset_minutes": Optional[int],  # Minutes to offset from local time
        }
        """
        self.timezone = config.get("timezone", None)
        self.format = config.get("format", "%Y-%m-%d %H:%M:%S")
        self.offset_hours = config.get("offset_hours", 0)
        self.offset_minutes = config.get("offset_minutes", 0)

        if self.timezone:
            try:
                self.tz = pytz.timezone(self.timezone)
            except pytz.UnknownTimeZoneError:
                self.tz = get_localzone()
        else:
            self.tz = get_localzone()

    def get_local_time(self) -> str:
        now = datetime.now(self.tz)
        offset = timedelta(hours=self.offset_hours, minutes=self.offset_minutes)
        adjusted_time = now + offset
        return adjusted_time.strftime(self.format)

    def run(self):
        local_time_str = self.get_local_time()
        return local_time_str