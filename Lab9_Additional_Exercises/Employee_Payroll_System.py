employees = []

def add_employees():

    try:
        number = int(input("\nEnter the number of employees: "))

        if number < 1:
            print("Error: At least one employee is required.")
            return

        for i in range(number):
            print(f"\nEnter details for Employee {i + 1}")

            name = input("Employee Name: ").strip()

            if not name:
                print("Error: Employee name cannot be empty.")
                continue

            hourly_rate = float(input("Hourly Wage: "))

            if hourly_rate < 0:
                print("Error: Wage cannot be negative.")
                continue

            hours_worked = float(input("Total Hours Worked: "))

            if hours_worked < 0:
                print("Error: Hours cannot be negative.")
                continue

            if hours_worked > 160:
                regular_hours = 160
                overtime_hours = hours_worked - 160

                base_salary = hourly_rate * regular_hours
                overtime_pay = overtime_hours * hourly_rate * 1.5

            else:
                base_salary = hourly_rate * hours_worked
                overtime_pay = 0

            total_salary = base_salary + overtime_pay

            employees.append({
                "name": name,
                "hourly_rate": hourly_rate,
                "hours_worked": hours_worked,
                "base_salary": base_salary,
                "overtime_pay": overtime_pay,
                "total_salary": total_salary
            })

            print("\nEmployee successfully added!")

    except ValueError:
        print("Invalid input! Please enter numbers correctly.")


def display_payroll():

    print("\n========== EMPLOYEE PAYROLL REPORT ==========")

    if not employees:
        print("No employee records available.")
        return

    for i, employee in enumerate(employees, start=1):

        print(f"\nEmployee {i}")
        print("Name:", employee["name"])
        print("Hourly Rate: ₱", format(employee["hourly_rate"], ".2f"))
        print("Total Hours Worked:", employee["hours_worked"])
        print("Base Salary: ₱", format(employee["base_salary"], ".2f"))
        print("Overtime Pay: ₱", format(employee["overtime_pay"], ".2f"))
        print("Total Salary: ₱", format(employee["total_salary"], ".2f"))

    print("\n==============================================")


while True:

    print("\n====== EMPLOYEE PAYROLL SYSTEM ======")
    print("1. Add Employees")
    print("2. Display Payroll")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":
        add_employees()

    elif choice == "2":
        display_payroll()

    elif choice == "3":
        print("\nThank you for using the Employee Payroll System!")
        break

    else:
        print("\nInvalid choice! Please select from 1 to 3.")
