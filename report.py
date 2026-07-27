from database import connect_db


def generate_employee_report(employee_id):

    print("\n========== EMPLOYEE REPORT ==========")

    month = input("Enter month (01-12): ")
    year = input("Enter year (YYYY): ")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT
            COUNT(*) AS total_days,

            SUM(
                CASE
                    WHEN status IN ('Present', 'Late', 'Overtime')
                    THEN 1
                    ELSE 0
                END
            ) AS present_days,

            SUM(
                CASE
                    WHEN status = 'Late'
                    THEN 1
                    ELSE 0
                END
            ) AS late_entries,

            COALESCE(
                SUM(
                    CASE
                        WHEN working_hours > 8
                        THEN working_hours - 8
                        ELSE 0
                    END
                ), 0
            ) AS overtime_hours,

            COALESCE(SUM(working_hours), 0)
            AS total_working_hours

        FROM attendance

        WHERE employee_id = %s
        AND MONTH(attendance_date) = %s
        AND YEAR(attendance_date) = %s
    """

    cursor.execute(query, (employee_id, month, year))

    result = cursor.fetchone()

    total_days = result[0] or 0
    present_days = result[1] or 0
    late_entries = result[2] or 0
    overtime_hours = result[3] or 0
    total_working_hours = result[4] or 0

    if total_days > 0:
        attendance_percentage = round(
            (present_days / total_days) * 100, 2
        )
    else:
        attendance_percentage = 0

    print("\nEmployee ID:", employee_id)
    print("Month:", month)
    print("Year:", year)
    print("Total Days:", total_days)
    print("Present Days:", present_days)
    print("Attendance:", attendance_percentage, "%")
    print("Late Entries:", late_entries)
    print("Overtime:", round(overtime_hours, 2), "hours")
    print("Total Working Hours:", round(total_working_hours, 2))

    # Save report to report.txt
    with open("report.txt", "a") as file:

        file.write("\n====================================\n")
        file.write("EMPLOYEE ATTENDANCE REPORT\n")
        file.write("====================================\n")
        file.write(f"Employee ID: {employee_id}\n")
        file.write(f"Month: {month}\n")
        file.write(f"Year: {year}\n")
        file.write(f"Total Days: {total_days}\n")
        file.write(f"Present Days: {present_days}\n")
        file.write(
            f"Attendance: {attendance_percentage}%\n"
        )
        file.write(f"Late Entries: {late_entries}\n")
        file.write(
            f"Overtime: {round(overtime_hours, 2)} hours\n"
        )
        file.write(
            f"Total Working Hours: "
            f"{round(total_working_hours, 2)}\n"
        )

    print("\nReport saved to report.txt")

    cursor.close()
    conn.close()


def generate_all_reports():

    print("\n========== HR MONTHLY REPORT ==========")

    month = input("Enter month (01-12): ")
    year = input("Enter year (YYYY): ")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT
            e.employee_id,
            e.Full_name,

            COUNT(a.attendance_id) AS total_days,

            SUM(
                CASE
                    WHEN a.status IN
                    ('Present', 'Late', 'Overtime')
                    THEN 1
                    ELSE 0
                END
            ) AS present_days,

            SUM(
                CASE
                    WHEN a.status = 'Late'
                    THEN 1
                    ELSE 0
                END
            ) AS late_entries,

            COALESCE(
                SUM(
                    CASE
                        WHEN a.working_hours > 8
                        THEN a.working_hours - 8
                        ELSE 0
                    END
                ), 0
            ) AS overtime

        FROM employees e

        LEFT JOIN attendance a
        ON e.employee_id = a.employee_id
        AND MONTH(a.attendance_date) = %s
        AND YEAR(a.attendance_date) = %s

        GROUP BY e.employee_id, e.Full_name
    """

    cursor.execute(query, (month, year))

    records = cursor.fetchall()

    if not records:
        print("\nNo employee records found.")
    else:

        with open("report.txt", "a") as file:

            file.write("\n\n")
            file.write("====================================\n")
            file.write("      HR MONTHLY EMPLOYEE REPORT\n")
            file.write("====================================\n")
            file.write(f"Month: {month}\n")
            file.write(f"Year: {year}\n")

            for record in records:

                employee_id = record[0]
                full_name = record[1]
                total_days = record[2] or 0
                present_days = record[3] or 0
                late_entries = record[4] or 0
                overtime = record[5] or 0

                if total_days > 0:
                    attendance_percentage = round(
                        (present_days / total_days) * 100,
                        2
                    )
                else:
                    attendance_percentage = 0

                print("\n--------------------------------")
                print("Employee ID:", employee_id)
                print("Name:", full_name)
                print("Total Days:", total_days)
                print("Present Days:", present_days)
                print(
                    "Attendance:",
                    attendance_percentage,
                    "%"
                )
                print("Late Entries:", late_entries)
                print(
                    "Overtime:",
                    round(overtime, 2),
                    "hours"
                )

                file.write("\n--------------------------------\n")
                file.write(f"Employee ID: {employee_id}\n")
                file.write(f"Name: {full_name}\n")
                file.write(f"Total Days: {total_days}\n")
                file.write(f"Present Days: {present_days}\n")
                file.write(
                    f"Attendance: {attendance_percentage}%\n"
                )
                file.write(
                    f"Late Entries: {late_entries}\n"
                )
                file.write(
                    f"Overtime: {round(overtime, 2)} hours\n"
                )

        print("\nMonthly reports saved to report.txt")

    cursor.close()
    conn.close()




        
