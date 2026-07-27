from database import connect_db
from datetime import datetime


def check_in(employee_id):

    print("\n========== CHECK IN ==========")

    today = datetime.now().date()
    current_time = datetime.now().time().replace(microsecond=0)

    conn = connect_db()
    cursor = conn.cursor()

    # Check whether employee already checked in today
    check_query = """
        SELECT attendance_id
        FROM attendance
        WHERE employee_id = %s
        AND attendance_date = %s
    """

    cursor.execute(check_query, (employee_id, today))

    existing = cursor.fetchone()

    if existing:
        print("You have already checked in today.")

    else:

        # 9:15 AM is considered the normal reporting time
        normal_time = datetime.strptime(
            "09:15:00",
            "%H:%M:%S"
        ).time()

        if current_time > normal_time:
            status = "Late"
        else:
            status = "Present"

        query = """
            INSERT INTO attendance
            (employee_id, attendance_date, check_in, status)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (employee_id, today, current_time, status)
        )

        conn.commit()

        print("Check-in successful!")
        print("Date:", today)
        print("Time:", current_time)
        print("Status:", status)

    cursor.close()
    conn.close()


def check_out(employee_id):

    print("\n========== CHECK OUT ==========")

    today = datetime.now().date()
    current_time = datetime.now().time().replace(microsecond=0)

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT attendance_id, check_in, check_out, status
        FROM attendance
        WHERE employee_id = %s
        AND attendance_date = %s
    """

    cursor.execute(query, (employee_id, today))

    record = cursor.fetchone()

    if not record:

        print("You have not checked in today.")

    elif record[1] is None:

        print("Check-in record is missing.")

    elif record[2] is not None:

        print("You have already checked out today.")

    else:

        attendance_id = record[0]
        check_in_value = record[1]
        status = record[3]

        # MySQL TIME may be returned as timedelta
        if isinstance(check_in_value, timedelta):

            total_seconds = int(
                check_in_value.total_seconds()
            )

            hours = total_seconds // 3600

            minutes = (
                total_seconds % 3600
            ) // 60

            seconds = total_seconds % 60

            check_in_time = time(
                hours,
                minutes,
                seconds
            )

        else:

            check_in_time = check_in_value

        check_in_datetime = datetime.combine(
            today,
            check_in_time
        )

        check_out_datetime = datetime.combine(
            today,
            current_time
        )

        working_seconds = (
            check_out_datetime - check_in_datetime
        ).total_seconds()

        working_hours = round(
            working_seconds / 3600,
            2
        )

        if working_hours > 8:

            final_status = "Overtime"

        else:

            final_status = status

        update_query = """
            UPDATE attendance
            SET check_out = %s,
                working_hours = %s,
                status = %s
            WHERE attendance_id = %s
        """

        cursor.execute(
            update_query,
            (
                current_time,
                working_hours,
                final_status,
                attendance_id
            )
        )

        conn.commit()

        print("\nCheck-out successful!")
        print("Check-out Time:", current_time)
        print("Working Hours:", working_hours)

        if working_hours > 8:

            overtime = round(
                working_hours - 8,
                2
            )

            print("Overtime:", overtime, "hours")

        print("Status:", final_status)

    cursor.close()
    conn.close()


def view_my_attendance(employee_id):

    print("\n========== MY ATTENDANCE ==========")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT attendance_date,
               check_in,
               check_out,
               working_hours,
               status
        FROM attendance
        WHERE employee_id = %s
        ORDER BY attendance_date DESC
    """

    cursor.execute(query, (employee_id,))

    records = cursor.fetchall()

    if not records:

        print("No attendance records found.")

    else:

        for record in records:

            print("--------------------------------")
            print("Date          :", record[0])
            print("Check-in      :", record[1])
            print("Check-out     :", record[2])
            print("Working Hours :", record[3])
            print("Status        :", record[4])

    cursor.close()
    conn.close()


def view_all_attendance():

    print("\n========== ALL ATTENDANCE ==========")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT a.employee_id,
               e.Full_name,
               a.attendance_date,
               a.check_in,
               a.check_out,
               a.working_hours,
               a.status
        FROM attendance a
        JOIN employees e
        ON a.employee_id = e.employee_id
        ORDER BY a.attendance_date DESC
    """

    cursor.execute(query)

    records = cursor.fetchall()

    if not records:

        print("No attendance records found.")

    else:

        for record in records:

            print("--------------------------------")
            print("Employee ID   :", record[0])
            print("Name          :", record[1])
            print("Date          :", record[2])
            print("Check-in      :", record[3])
            print("Check-out     :", record[4])
            print("Working Hours :", record[5])
            print("Status        :", record[6])

    cursor.close()
    conn.close()

def export_attendance_to_file():

    print("\n========== EXPORT ATTENDANCE ==========")

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT
            a.employee_id,
            e.Full_name,
            a.attendance_date,
            a.check_in,
            a.check_out,
            a.working_hours,
            a.status
        FROM attendance a
        JOIN employees e
        ON a.employee_id = e.employee_id
        ORDER BY a.attendance_date DESC
    """

    cursor.execute(query)

    records = cursor.fetchall()

    with open("attendance.txt", "w") as file:

        file.write("============================================\n")
        file.write("       EMPLOYEE ATTENDANCE RECORDS\n")
        file.write("============================================\n\n")

        file.write(
            "Employee ID | Name | Date | Check-in | "
            "Check-out | Working Hours | Status\n"
        )

        file.write("-" * 100 + "\n")

        for record in records:

            employee_id = record[0]
            full_name = record[1]
            attendance_date = record[2]
            check_in_time = record[3]
            check_out_time = record[4]
            working_hours = record[5]
            status = record[6]

            file.write(
                f"{employee_id} | "
                f"{full_name} | "
                f"{attendance_date} | "
                f"{check_in_time} | "
                f"{check_out_time} | "
                f"{working_hours} | "
                f"{status}\n"
            )

    print("Attendance records exported to attendance.txt")

    cursor.close()
    conn.close()