from copy import deepcopy


class Normalizer:

    DEFAULTS = {
        "intent": "general_chat",
        "title": "",
        "description": "",
        "priority": None,
        "category": "General",
        "due_date": None,
        "due_time": None,
        "estimated_duration": None,
        "reminder_before": None,
        "recurrence": None,
        "location": None,
        "notes": None,
    }

    PRIORITY_MAP = {
        "high": "High",
        "urgent": "High",
        "important": "High",
        "deadline": "High",

        "medium": "Medium",
        "normal": "Medium",

        "low": "Low",
    }

    VALID_CATEGORIES = {
        "College",
        "Work",
        "Finance",
        "Health",
        "Personal",
        "Shopping",
        "Travel",
        "Fitness",
        "General",
    }

    @classmethod
    def normalize(cls, data: dict) -> dict:

        result = deepcopy(cls.DEFAULTS)

        result.update(data)
        # Ensure required string fields are never None
        result["title"] = result.get("title") or ""
        result["description"] = result.get("description") or ""
        priority = result.get("priority")

        if priority:
            priority = priority.strip().lower()
            result["priority"] = cls.PRIORITY_MAP.get(priority, "Medium")
        else:
            result["priority"] = "Medium"

        # -----------------------------
        # Normalize Priority
        # -----------------------------

        priority = result.get("priority")

        if priority:
            priority = priority.strip().lower()
            result["priority"] = cls.PRIORITY_MAP.get(priority, "Medium")
        else:
            result["priority"] = "Medium"

        # -----------------------------
        # Normalize Category
        # -----------------------------

        category = result.get("category")

        if not category:

            result["category"] = "General"

        elif category.title() not in cls.VALID_CATEGORIES:

            result["category"] = "General"

        else:

            result["category"] = category.title()

        # -----------------------------
        # Trim Strings
        # -----------------------------

        for key, value in result.items():

            if isinstance(value, str):

                result[key] = value.strip()

        return result