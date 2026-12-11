# === Stage 16: Быстрые фильтры ===
# Project: LaundryPlan
from datetime import date, timedelta


def loadings_today(loadings):
    return [item for item in loadings if item["date"] == date.today()]


def loadings_this_week(loadings):
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    return [item for item in loadings if week_start <= item["date"] <= week_end]


def overdue_loadings(loadings):
    return [item for item in loadings if item["date"] < date.today()]


def filter_loadings(loadings, mode):
    if mode == "today":
        return loadings_today(loadings)
    if mode == "this_week":
        return loadings_this_week(loadings)
    if mode == "overdue":
        return overdue_loadings(loadings)
    return loadings
