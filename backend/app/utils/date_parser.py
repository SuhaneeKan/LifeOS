from datetime import date, datetime, timedelta
from typing import Optional
import re

import dateparser


class DateParser:

    @staticmethod
    def parse_date(value: Optional[str]):
        print("DATE INPUT:", value)

        if not value:
            return None

        value = value.strip().lower()
        today = date.today()

        # ----------------------------
        # Relative Dates
        # ----------------------------

        if value == "today":
            return today

        if value == "tomorrow":
            return today + timedelta(days=1)

        if value == "day after tomorrow":
            return today + timedelta(days=2)

        # ----------------------------
        # Extract "1st", "31st" even from:
        # "by 1st"
        # "before 15th"
        # "on 31st"
        # ----------------------------

        match = re.search(r"\b(\d{1,2})(st|nd|rd|th)\b", value)

        if match:

            day = int(match.group(1))

            month = today.month
            year = today.year

            try:

                candidate = date(year, month, day)

                # If date already passed this month,
                # move to next month
                if candidate < today:

                    if month == 12:
                        month = 1
                        year += 1
                    else:
                        month += 1

                    candidate = date(year, month, day)

                return candidate

            except ValueError:
                return None

        # ----------------------------
        # Handle:
        # 1 July
        # 15 August
        # ----------------------------

        match = re.fullmatch(r"(\d{1,2})\s+([a-zA-Z]+)", value)

        if match:

            day = int(match.group(1))
            month_name = match.group(2).title()

            for fmt in ("%B", "%b"):
                try:
                    month = datetime.strptime(month_name, fmt).month

                    candidate = date(today.year, month, day)

                    if candidate < today:
                        candidate = date(today.year + 1, month, day)

                    return candidate

                except ValueError:
                    pass

        # ----------------------------
        # Handle:
        # July 1
        # Aug 15
        # ----------------------------

        match = re.fullmatch(r"([a-zA-Z]+)\s+(\d{1,2})", value)

        if match:

            month_name = match.group(1).title()
            day = int(match.group(2))

            for fmt in ("%B", "%b"):
                try:
                    month = datetime.strptime(month_name, fmt).month

                    candidate = date(today.year, month, day)

                    if candidate < today:
                        candidate = date(today.year + 1, month, day)

                    return candidate

                except ValueError:
                    pass

        # ----------------------------
        # ISO Date
        # ----------------------------

        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            pass

        # ----------------------------
        # Fallback to dateparser
        # (great for "next Monday", "Friday", etc.)
        # ----------------------------
        # ----------------------------
        # Handle:
        # next Monday
        # next Tuesday
        # Monday
        # Friday
        # ----------------------------

        weekdays = {
            "monday": 0,
            "tuesday": 1,
            "wednesday": 2,
            "thursday": 3,
            "friday": 4,
            "saturday": 5,
            "sunday": 6,
        }

        # next Monday
        match = re.fullmatch(r"next\s+(monday|tuesday|wednesday|thursday|friday|saturday|sunday)", value)

        if match:
            target = weekdays[match.group(1)]

            days_ahead = (target - today.weekday()) % 7

            # "next Monday" should always mean the following week
            if days_ahead == 0:
                days_ahead = 7

            days_ahead += 7

            return today + timedelta(days=days_ahead)

        # Monday / Friday
        match = re.fullmatch(r"(monday|tuesday|wednesday|thursday|friday|saturday|sunday)", value)

        if match:
            target = weekdays[match.group(1)]

            days_ahead = (target - today.weekday()) % 7

            if days_ahead == 0:
                days_ahead = 7

            return today + timedelta(days=days_ahead)

        parsed = dateparser.parse(
            value,
            settings={
                "PREFER_DATES_FROM": "future"
            }
        )

        if parsed:
            return parsed.date()

        return None

    @staticmethod
    def parse_time(value: Optional[str]):

        if not value:
            return None

        parsed = dateparser.parse(value)

        if parsed:
            return parsed.time()

        return None