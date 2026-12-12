
class Employee:
    def __init__(self, name, role, hourly_rate, hours):
        self.name = name
        self.role = role
        self.hourly_rate = hourly_rate
        self.hours = hours

    def __repr__(self):
        return f"{self.name} ({self.role})"
