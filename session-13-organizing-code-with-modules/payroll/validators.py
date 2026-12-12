
def validate_salary(rate):
    if not isinstance(rate, (int, float)) or rate <= 0:
        raise ValueError(f"Bad rate: {rate}")
    return float(rate)


def validate_hours(hours):
    if not isinstance(hours, (int, float)) or hours < 0 or hours > 80:
        raise ValueError(f"Bad hours: {hours}")
    return float(hours)
