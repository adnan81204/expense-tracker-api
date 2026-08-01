def validate_expense(data):
    required_fields = ["title", "amount", "category", "date"]

    for field in required_fields:
        if field not in data:
            return False, f"{field} is required"

    return True, ""