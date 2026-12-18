# === Stage 19: Массовое обновление ===
# Project: LaundryPlan
def preview_changes(loadings, changes):
    """
    Предварительный просмотр изменений для выбранных загрузок.
    changes: список кортежей (id, поля_обновления)
    """
    changes_text = []
    for loading_id, update in changes:
        loading = None
        for l in loadings:
            if l["id"] == loading_id:
                loading = l
                break
        if loading is None:
            continue
        changes_text.append(
            f"Загрузка #{loading_id}:\n"
            f"  Название: {loading['name']} -> {update.get('name', loading['name'])}\n"
            f"  Ткань: {loading['fabric']} -> {update.get('fabric', loading['fabric'])}\n"
            f"  Температура: {loading['temperature']} -> {update.get('temperature', loading['temperature'])}\n"
            f"  Дата: {loading['date']} -> {update.get('date', loading['date'])}\n"
        )
    return "\n".join(changes_text)


def apply_batch_changes(loadings, changes):
    """
    Применяет массовое обновление выбранных загрузок по условию.
    changes: список кортежей (id, поля_обновления)
    """
    for loading_id, update in changes:
        for loading in loadings:
            if loading["id"] == loading_id:
                if "name" in update:
                    loading["name"] = update["name"]
                if "fabric" in update:
                    loading["fabric"] = update["fabric"]
                if "temperature" in update:
                    loading["temperature"] = update["temperature"]
                if "date" in update:
                    loading["date"] = update["date"]
    return loadings
