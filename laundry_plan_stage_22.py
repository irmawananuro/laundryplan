# === Stage 22: История изменений ===
# Project: LaundryPlan
from datetime import datetime


class ChangeLog:
    def __init__(self):
        self._entries = []

    def add(self, field, old_value, new_value, user):
        self._entries.append(
            {
                "field": field,
                "old_value": old_value,
                "new_value": new_value,
                "user": user,
                "timestamp": datetime.now().isoformat(),
            }
        )

    def __iter__(self):
        return iter(self._entries)

    def __len__(self):
        return len(self._entries)
