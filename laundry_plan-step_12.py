# === Stage 12: Поиск по нескольким словам ===
# Project: LaundryPlan
from typing import List, Dict, Iterable


def _tokenize(query: str) -> List[str]:
    cleaned = query.replace("-", " - ").strip()
    return [token for token in cleaned.split() if token]


def _matches(record: Dict, tokens: List[str]) -> bool:
    for token in tokens:
        if token.startswith("-"):
            word = token[1:].lower()
            if word in record.get("name", "").lower():
                return False
        else:
            word = token.lower()
            if word not in record.get("name", "").lower() and \
               word not in record.get("fabric", "").lower() and \
               word not in record.get("temperature", "").lower() and \
               word not in record.get("date", "").lower():
                return False
    return True


def search_loads(query: str, loads: Iterable[Dict]) -> List[Dict]:
    tokens = _tokenize(query)
    return [load for load in loads if _matches(load, tokens)]


if __name__ == "__main__":
    sample = [
        {"name": "Хлопок", "fabric": "Хлопок", "temperature": 30, "date": "2024-05-01"},
        {"name": "Шерсть", "fabric": "Шерсть", "temperature": 30, "date": "2024-05-02"},
        {"name": "Шелк", "fabric": "Шелк", "temperature": 30, "date": "2024-05-03"},
        {"name": "Джинсы", "fabric": "Деним", "temperature": 40, "date": "2024-05-04"},
    ]
    print(search_loads("хлопок 30", sample))
    print(search_loads("шерсть шелк", sample))
    print(search_loads("-шерсть хлопок", sample))
