# === Stage 24: Совместимость вещей ===
# Project: LaundryPlan
def check_washable_together(loadings):
    """Проверяет, можно ли стирать загрузки вместе по цвету и ткани."""
    compatible = True
    reasons = []

    for i in range(len(loadings)):
        for j in range(i + 1, len(loadings)):
            a = loadings[i]
            b = loadings[j]

            if not _colors_compatible(a, b):
                compatible = False
                reasons.append(
                    f"{a.get('name', 'загрузка')} и {b.get('name', 'загрузка')}: конфликт цветов"
                )
                continue

            if not _fabrics_compatible(a, b):
                compatible = False
                reasons.append(
                    f"{a.get('name', 'загрузка')} и {b.get('name', 'загрузка')}: конфликт тканей"
                )

    return compatible, reasons


def _colors_compatible(a, b):
    light = {"белый", "бежевый", "светло-серый", "светло-голубой"}
    dark = {"чёрный", "тёмно-синий", "тёмно-серый", "бордовый"}
    bright = {"красный", "жёлтый", "зелёный", "синий", "розовый"}

    color_a = a.get("color", "").lower()
    color_b = b.get("color", "").lower()

    if color_a in light and color_b in dark:
        return False
    if color_a in dark and color_b in light:
        return False
    if color_a in bright and color_b in bright:
        return False
    if color_a in light and color_b in light:
        return True
    if color_a in dark and color_b in dark:
        return True

    return True


def _fabrics_compatible(a, b):
    delicate = {"шелк", "шерсть", "трикотаж"}
    sturdy = {"хлопок", "льн", "синтетика", "деним"}

    fabric_a = a.get("fabric", "").lower()
    fabric_b = b.get("fabric", "").lower()

    if fabric_a in delicate and fabric_b in delicate:
        return True
    if fabric_a in sturdy and fabric_b in sturdy:
        return True
    if fabric_a in delicate and fabric_b in sturdy:
        return False
    if fabric_a in sturdy and fabric_b in delicate:
        return False

    return True


if __name__ == "__main__":
    loads = [
        {"name": "Белая рубашка", "color": "белый", "fabric": "хлопок"},
        {"name": "Чёрные джинсы", "color": "чёрный", "fabric": "деним"},
        {"name": "Шерстяной свитер", "color": "серый", "fabric": "шерсть"},
        {"name": "Красная футболка", "color": "красный", "fabric": "хлопок"},
    ]

    compatible, reasons = check_washable_together(loads)
    if compatible:
        print("Все загрузки можно стирать вместе.")
    else:
        print("Некоторые загрузки нельзя стирать вместе:")
        for reason in reasons:
            print(f"  - {reason}")
