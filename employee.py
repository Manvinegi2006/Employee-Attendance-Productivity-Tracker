from database import connect_db


def add_employee():

    print("\n========== ADD EMPLOYEE ==========")

    employee_id = input("Employee ID: ")
    full_name = input("Full Name: ")
    gender = input("Gender: ")
    department = input("Department: ")
    designation = input("Designation: ")
    email = input("Email: ")
    phone = input("Phone: ")
    join_date = input("Join Date (YYYY-MM-DD): ")
    salary = float(input("Salary: "))

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        INSERT INTO employees
        (employee_id, Full_name, gender, department, designation,
         email, phone, join_date, salary)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        employee_id,
        full_name,
        gender,
        department,
        designation,
        email,
        phone,
        join_date,
        salary
    )

    try:
        cursor.execute(query, values)
        conn.commit()
        print("\nEmployee added successfully!")

    except Exception as e:
        print("\nError:", e)

    finally:
        cursor.close()
        conn.close()


def view_employees():

    print("\n========== ALL EMPLOYEES ==========")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT employee_id, Full_name, gender, department,
               designation, email, phone, join_date, salary
        FROM employees
    """

    cursor.execute(query)

    employees = cursor.fetchall()

    if not employees:
        print("No employees found.")

    else:

        for emp in employees:

            print("--------------------------------")
            print("Employee ID :", emp[0])
            print("Name        :", emp[1])
            print("Gender      :", emp[2])
            print("Department  :", emp[3])
            print("Designation :", emp[4])
            print("Email       :", emp[5])
            print("Phone       :", emp[6])
            print("Join Date   :", emp[7])
            print("Salary      :", emp[8])

    cursor.close()
    conn.close()


def view_employee_profile(employee_id):

    print("\n========== MY PROFILE ==========")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT employee_id, Full_name, gender, department,
               designation, email, phone, join_date, salary
        FROM employees
        WHERE employee_id = %s
    """

    cursor.execute(query, (employee_id,))

    employee = cursor.fetchone()

    if employee:

        print("Employee ID :", employee[0])
        print("Name        :", employee[1])
        print("Gender      :", employee[2])
        print("Department  :", employee[3])
        print("Designation :", employee[4])
        print("Email       :", employee[5])
        print("Phone       :", employee[6])
        print("Join Date   :", employee[7])
        print("Salary      :", employee[8])

    else:
        print("Employee not found.")

    cursor.close()
    conn.close()


def delete_employee():

    print("\n========== DELETE EMPLOYEE ==========")

    employee_id = input("Enter Employee ID: ")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        DELETE FROM employees
        WHERE employee_id = %s
    """

    try:

        cursor.execute(query, (employee_id,))
        conn.commit()

        if cursor.rowcount > 0:
            print("Employee deleted successfully!")

        else:
            print("Employee not found.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()