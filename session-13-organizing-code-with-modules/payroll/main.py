
from models import Employee
from validators import validate_salary, validate_hours
from reports import payroll_report


def main() -> None:
    employees = [
        Employee("Alice", "Dev", validate_salary(55), validate_hours(45)),
        Employee("Bob", "Design", validate_salary(45), validate_hours(40)),
    ]

    payroll_report(employees)


if __name__ == "__main__":
    main()
