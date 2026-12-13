# === Stage 17: Поиск дубликатов ===
# Project: LaundryPlan
import datetime


def normalize_load(name: str, fabric: str, temperature: int) -> tuple:
    """Нормализует поля загрузки к сопоставимому виду для поиска дубликатов."""
    clean_name = " ".join(name.split()).lower().strip()
    clean_fabric = " ".join(fabric.split()).lower().strip()
    normalized_temp = int(temperature)
    return (clean_name, clean_fabric, normalized_temp)


def loads_are_duplicates(load_a, load_b) -> bool:
    """Сравнивает две загрузки по нормализованным значениям полей."""
    if isinstance(load_a, str) and isinstance(load_b, str):
        return normalize_load(load_a, "", 0) == normalize_load(load_b, "", 0)
    return normalize_load(load_a.name, load_a.fabric, load_a.temperature) == \
        normalize_load(load_b.name, load_b.fabric, load_b.temperature)


def find_duplicate_loads(loads) -> list:
    """Находит группы дубликатов среди списка загрузок.

    Возвращает список списков, где каждый внутренний список содержит индексы
    взаимно дублирующихся загрузок.
    """
    duplicates = []
    used = set()
    for i in range(len(loads)):
        if i in used:
            continue
        group = [i]
        used.add(i)
        for j in range(i + 1, len(loads)):
            if j in used:
                continue
            if loads_are_duplicates(loads[i], loads[j]):
                group.append(j)
                used.add(j)
        if len(group) > 1:
            duplicates.append(group)
    return duplicates


def deduplicate_loads(loads) -> list:
    """Убирает дубликаты из списка загрузок, оставляя первый экземпляр.

    Возвращает новый список без взаимно дублирующихся загрузок.
    """
    seen = set()
    result = []
    for load in loads:
        key = normalize_load(load.name, load.fabric, load.temperature)
        if key in seen:
            continue
        seen.add(key)
        result.append(load)
    return result
