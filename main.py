from login import login, export_login_to_file

from employee import (
    add_employee,
    view_employees,
    view_employee_profile,
    delete_employee
)

from attendance import (
    check_in,
    check_out,
    view_my_attendance,
    view_all_attendance,
    export_attendance_to_file
)

from report import (
    generate_employee_report,
    generate_all_reports
)


def hr_menu():

    while True:

        print("\n================================")
        print("          HR DASHBOARD")
        print("================================")

        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Delete Employee")
        print("4. View All Attendance")
        print("5. Generate Monthly Reports")
        print("6. Export Login Data")
        print("7. Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            add_employee()

        elif choice == "2":

            view_employees()

        elif choice == "3":

            delete_employee()

        elif choice == "4":
            view_all_attendance()
            export_attendance_to_file()

        elif choice == "5":

            generate_all_reports()

        elif choice == "6":
            export_login_to_file()
            
        elif choice == "7":
            print("HR Logout Successful!")
            break

        else:

            print("Invalid choice!")


def employee_menu(employee_id):

    while True:

        print("\n================================")
        print("       EMPLOYEE DASHBOARD")
        print("================================")

        print("1. View Profile")
        print("2. Check In")
        print("3. Check Out")
        print("4. View My Attendance")
        print("5. View My Monthly Report")
        print("6. Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            view_employee_profile(employee_id)

        elif choice == "2":

            check_in(employee_id)

        elif choice == "3":

            check_out(employee_id)

        elif choice == "4":

            view_my_attendance(employee_id)

        elif choice == "5":

            generate_employee_report(employee_id)

        elif choice == "6":

            print("Employee Logout Successful!")
            break

        else:

            print("Invalid choice!")


def main():

    print("\n========================================")
    print(" EMPLOYEE ATTENDANCE & PRODUCTIVITY")
    print("             TRACKER")
    print("========================================")

    user = login()

    if user is None:

        print("Program ended.")
        return

    if user["role"] == "HR":

        print("\nWelcome HR!")
        hr_menu()

    elif user["role"] == "Employee":

        print("\nWelcome Employee!")
        employee_menu(user["employee_id"])

    else:

        print("Unknown role.")


if __name__ == "__main__":
    main()