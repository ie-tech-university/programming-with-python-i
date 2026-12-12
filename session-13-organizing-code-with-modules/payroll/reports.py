
from calculator import calc_gross, calc_tax


def payroll_report(employees):
    print("PAYROLL REPORT")

    for emp in employees:
        g = calc_gross(emp)
        t = calc_tax(g)
        print(f"  {emp.name}: Gross ${g:.2f}, Tax ${t:.2f}, Net ${g-t:.2f}")
