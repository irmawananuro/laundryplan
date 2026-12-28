# === Stage 23: Просмотр истории ===
# Project: LaundryPlan
from datetime import date


def format_load(load: dict) -> str:
    if not load:
        return ""
    return (
        f"{load.get('название', '')} "
        f"| ткань: {load.get('ткань', '')} "
        f"| {load.get('температура', '')}°C "
        f"| {load.get('дата', '')}"
    )


def render_history(loads: list) -> str:
    if not loads:
        return "История пуста"
    lines = [format_load(load) for load in loads]
    return "\n".join(lines)


def compact_load(load: dict) -> str:
    return f"{load.get('название', '')}: {load.get('ткань', '')}, {load.get('температура', '')}°C, {load.get('дата', '')}"


def main() -> None:
    sample = [
        {"название": "Халат", "ткань": "Хлопок", "температура": 30, "дата": "2024-06-01"},
        {"название": "Головка", "ткань": "Синтетика", "температура": 40, "дата": "2024-06-02"},
    ]
    print(render_history(sample))


if __name__ == "__main__":
    main()
