# === Stage 18: Слияние записей ===
# Project: LaundryPlan
def merge_loads(first_load, second_load):
    """Merge two load records, picking a winner for each field."""
    fields = ["name", "fabric", "temperature", "date"]
    winners = {}
    for field in fields:
        if field in first_load:
            winners[field] = first_load[field]
        elif field in second_load:
            winners[field] = second_load[field]
        else:
            winners[field] = None
    return winners

if __name__ == "__main__":
    load1 = {"name": "Delicate", "fabric": "Silk", "temperature": 30, "date": "2025-01-10"}
    load2 = {"name": "Cotton", "fabric": "Cotton", "temperature": 40, "date": "2025-01-12"}
    result = merge_loads(load1, load2)
    print(result)
