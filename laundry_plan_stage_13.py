# === Stage 13: Теги ===
# Project: LaundryPlan
class Tag:
    def __init__(self, name, color=None):
        self.name = name
        self.color = color

    def __repr__(self):
        return f"Tag(name={self.name!r}, color={self.color!r})"


class TagStore:
    def __init__(self):
        self._tags = {}

    def add(self, name):
        if not name or not name.strip():
            raise ValueError("Имя тега не может быть пустым")
        name = name.strip()
        if name in self._tags:
            return self._tags[name]
        tag = Tag(name)
        self._tags[name] = tag
        return tag

    def remove(self, name):
        return self._tags.pop(name, None)

    def get(self, name):
        return self._tags.get(name.strip()) if name else None

    def find(self, name):
        return self.get(name)

    def __contains__(self, name):
        return self.get(name) is not None

    def __len__(self):
        return len(self._tags)


class Taggable:
    def __init__(self):
        self.tags = []

    def add_tag(self, name):
        tag = self._resolve(name)
        if tag is None:
            raise ValueError(f"Тег '{name}' не найден")
        if tag not in self.tags:
            self.tags.append(tag)
        return tag

    def remove_tag(self, name):
        tag = self._resolve(name)
        if tag is None:
            raise ValueError(f"Тег '{name}' не найден")
        if tag in self.tags:
            self.tags.remove(tag)
        return tag

    def _resolve(self, name):
        if isinstance(name, Tag):
            return name
        return self._tag_store.get(name)

    def find_tag(self, name):
        if isinstance(name, Tag):
            return name
        name = name.strip().lower()
        return next(
            (t for t in self.tags if t.name.strip().lower() == name), None
        )

    def __contains__(self, name):
        if isinstance(name, Tag):
            return name in self.tags
        return self.find_tag(name) is not None

    def __len__(self):
        return len(self.tags)
