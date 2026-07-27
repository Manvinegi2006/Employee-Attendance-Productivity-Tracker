from database import connect_db
from report import generate_report


# ---------------- ADD EMPLOYEE ---------------- #

def add_employee():

    conn = connect_db()
    cursor = conn.cursor()

    employee_id = input("Employee ID: ")
    full_name = input("Full Name: ")
    gender = input("Gender: ")
    department = input("Department: ")
    designation = input("Designation: ")
    email = input("Email: ")
    phone = input("Phone: ")
    join_date = input("Join Date (YYYY-MM-DD): ")
    salary = float(input("Salary: "))

    cursor.execute("""
        INSERT INTO employees
        (employee_id, Full_name, gender, department,
         designation, email, phone, join_date, salary)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """,
    (
        employee_id,
        full_name,
        gender,
        department,
        designation,
        email,
        phone,
        join_date,
        salary
    ))

    conn.commit()
    conn.close()

    print("\nEmployee Added Successfully!")


# ---------------- VIEW EMPLOYEES ---------------- #

def view_employee():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")

    records = cursor.fetchall()

    print("\n========== EMPLOYEE LIST ==========\n")

    for row in records:
        print("--------------------------------------")
        print("Employee ID :", row[0])
        print("Full Name   :", row[1])
        print("Gender      :", row[2])
        print("Department  :", row[3])
        print("Designation :", row[4])
        print("Email       :", row[5])
        print("Phone       :", row[6])
        print("Join Date   :", row[7])
        print("Salary      :", row[8])

    conn.close()


# ---------------- DELETE EMPLOYEE ---------------- #

def delete_employee():

    conn = connect_db()
    cursor = conn.cursor()

    emp_id = input("Enter Employee ID: ")

    cursor.execute(
        "DELETE FROM employees WHERE employee_id=%s",
        (emp_id,)
    )

    conn.commit()
    conn.close()

    print("\nEmployee Deleted Successfully!")


# ---------------- UPDATE EMPLOYEE ---------------- #

def update_employee():

    conn = connect_db()
    cursor = conn.cursor()

    emp_id = input("Enter Employee ID: ")

    cursor.execute(
        "SELECT * FROM employees WHERE employee_id=%s",
        (emp_id,)
    )

    if cursor.fetchone() is None:
        print("Employee not found.")
        conn.close()
        return

    full_name = input("Full Name: ")
    gender = input("Gender: ")
    department = input("Department: ")
    designation = input("Designation: ")
    email = input("Email: ")
    phone = input("Phone: ")
    salary = float(input("Salary: "))

    cursor.execute("""
        UPDATE employees
        SET Full_name=%s,
            gender=%s,
            department=%s,
            designation=%s,
            email=%s,
            phone=%s,
            salary=%s
        WHERE employee_id=%s
    """,
    (
        full_name,
        gender,
        department,
        designation,
        email,
        phone,
        salary,
        emp_id
    ))

    conn.commit()
    conn.close()

    print("\nEmployee Updated Successfully!")


# ---------------- SEARCH EMPLOYEE ---------------- #

def search_employee():

    conn = connect_db()
    cursor = conn.cursor()

    emp_id = input("Enter Employee ID: ")

    cursor.execute(
        "SELECT * FROM employees WHERE employee_id=%s",
        (emp_id,)
    )

    row = cursor.fetchone()

    if row:
        print("\n========== EMPLOYEE DETAILS ==========")
        print("Employee ID :", row[0])
        print("Full Name   :", row[1])
        print("Gender      :", row[2])
        print("Department  :", row[3])
        print("Designation :", row[4])
        print("Email       :", row[5])
        print("Phone       :", row[6])
        print("Join Date   :", row[7])
        print("Salary      :", row[8])
    else:
        print("Employee not found.")

    conn.close()


# ---------------- HR MENU ---------------- #

def hr_menu():

    while True:

        print("\n========== HR MENU ==========")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Generate Report")
        print("7. Logout")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employee()

        elif choice == "3":
            update_employee()

        elif choice == "4":
            delete_employee()

        elif choice == "5":
            search_employee()

        elif choice == "6":
            generate_report()

        elif choice == "7":
            print("\nLogout Successfully!")
            break

        else:
            print("Invalid Choice!")