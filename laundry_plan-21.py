# === Stage 21: Смена статуса ===
# Project: LaundryPlan
def transition_status(loading, new_status, reason):
    """
    Смена статуса загрузки с проверкой допустимого перехода.
    loading — объект загрузки со статусом и списком переходов.
    """

    current_status = loading["status"]

    allowed = loading.get("transitions", {}).get(current_status, [])

    if new_status not in allowed:
        raise ValueError(
            "Запрещённый переход из '{}' в '{}': {}".format(
                current_status, new_status, allowed
            )
        )

    loading["status"] = new_status
    loading["status_history"].append({
        "from": current_status,
        "to": new_status,
        "reason": reason,
        "timestamp": datetime.now().isoformat(),
    })

    return loading


def add_loading(name, fabric, temperature, date, status="queued"):
    """
    Создание новой загрузки с начальным статусом и пустой историей.
    """

    return {
        "name": name,
        "fabric": fabric,
        "temperature": temperature,
        "date": date,
        "status": status,
        "transitions": {
            "queued": ["in_progress", "cancelled"],
            "in_progress": ["completed", "paused"],
            "paused": ["in_progress", "completed"],
            "completed": [],
            "cancelled": [],
        },
        "status_history": [],
    }


def get_last_reason(loading):
    """
    Возвращает причину последнего изменения статуса, если он был.
    """

    if not loading.get("status_history"):
        return None

    return loading["status_history"][-1]["reason"]
