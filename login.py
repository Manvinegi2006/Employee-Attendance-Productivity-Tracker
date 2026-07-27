from database import connect_db


def login():

    print("\n========== LOGIN ==========")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT username, role, employee_id
        FROM login
        WHERE username = %s AND password = %s
    """

    cursor.execute(query, (username, password))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        print("\nLogin Successful!")
        print("Role:", user[1])

        return {
            "username": user[0],
            "role": user[1],
            "employee_id": user[2]
        }

    else:
        print("\nInvalid username or password!")
        return None

def export_login_to_file():

    print("\n========== EXPORT LOGIN DATA ==========")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT username, password, role, employee_id
        FROM login
    """

    cursor.execute(query)

    records = cursor.fetchall()

    with open("login.txt", "w") as file:

        file.write("============================================\n")
        file.write("             LOGIN USER RECORDS\n")
        file.write("============================================\n\n")

        file.write(
            "Username | Password | Role | Employee ID\n"
        )

        file.write("-" * 60 + "\n")

        for record in records:

            username = record[0]
            password = record[1]
            role = record[2]
            employee_id = record[3] or "N/A"

            file.write(
                f"{username} | "
                f"{password} | "
                f"{role} | "
                f"{employee_id}\n"
            )

    print("Login data exported to login.txt")

    cursor.close()
    conn.close()