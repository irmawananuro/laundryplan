# === Stage 14: Группировка ===
# Project: LaundryPlan
from collections import defaultdict


def group_by_fabric(loads):
    """Группирует загрузы по полю «ткань» и считает количество в каждой группе."""
    groups = defaultdict(list)
    counts = defaultdict(int)

    for load in loads:
        fabric = load["ткань"]
        groups[fabric].append(load)
        counts[fabric] += 1

    return groups, counts


def summary(groups, counts):
    """Формирует читаемый отчёт о группах и количествах."""
    if not counts:
        return "Загруз не найдено."

    lines = []
    for fabric in sorted(counts, key=counts.get, reverse=True):
        lines.append(f"{fabric}: {counts[fabric]} загрузка(зок)")
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"название": "Полотенца", "ткань": "Хлопок", "температура": 40, "дата": "2024-05-01"},
        {"название": "Футболки", "ткань": "Синтетика", "температура": 30, "дата": "2024-05-02"},
        {"название": "Постельное", "ткань": "Хлопок", "температура": 60, "дата": "2024-05-03"},
    ]

    groups, counts = group_by_fabric(sample)
    print(summary(groups, counts))
