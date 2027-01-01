# === Stage 25: Месячный отчёт ===
# Project: LaundryPlan
from datetime import datetime, timedelta


class MonthlyReport:
    def __init__(self, name, date, cycles):
        self.name = name
        self.date = date
        self.cycles = cycles

    @property
    def month(self):
        return self.date.year, self.date.month

    def total_cycles(self):
        return len(self.cycles)

    def total_loads(self):
        return sum(len(c.loads) for c in self.cycles)

    def average_loads(self):
        total = self.total_loads()
        count = self.total_cycles()
        return round(total / count, 2) if count else 0.0

    def build_report(self, previous_report):
        current = MonthlyReport(self.name, self.date, self.cycles)
        previous = MonthlyReport(self.name, previous_report.date, previous_report.cycles)

        current_total = current.total_cycles()
        previous_total = previous.total_cycles()

        if previous_total == 0:
            change = 0
            change_pct = 0.0
        else:
            change = current_total - previous_total
            change_pct = round((change / previous_total) * 100, 1)

        current_avg = current.average_loads()
        previous_avg = previous.average_loads()
        avg_change = round(current_avg - previous_avg, 2)

        return {
            "name": current.name,
            "month": current.month,
            "current_cycles": current_total,
            "previous_cycles": previous_total,
            "change": change,
            "change_percent": change_pct,
            "current_average_loads": current_avg,
            "previous_average_loads": previous_avg,
            "average_loads_change": avg_change,
        }


def format_report(report):
    name = report["name"]
    month = report["month"]
    cycles = report["current_cycles"]
    change = report["change"]
    pct = report["change_percent"]
    avg_change = report["average_loads_change"]

    direction = "увеличилось" if change > 0 else "уменьшилось"
    if change == 0:
        direction = "осталось без изменений"

    return (
        f"Отчёт за {month[0]} год, месяц {month[1]}: {name}\n"
        f"Всего циклов: {cycles} (изменение: {change} циклов, "
        f"{direction} на {abs(pct)}%)\n"
        f"Средняя загрузка: {report['current_average_loads']} "
        f"(изменение: {avg_change} загрузок)"
    )
