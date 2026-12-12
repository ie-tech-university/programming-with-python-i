
def calc_gross(emp):
    base = emp.hourly_rate * min(emp.hours, 40)
    ot = max(0, emp.hours - 40) * emp.hourly_rate * 1.5
    return round(base + ot, 2)


def calc_tax(gross):
    if gross <= 1000:
        return round(gross * 0.10, 2)
    elif gross <= 3000:
        return round(gross * 0.20, 2)
    return round(gross * 0.30, 2)
