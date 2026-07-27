import streamlit as st
import pandas as pd
from database import connect_db


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Employee Attendance & Productivity Tracker",
    page_icon="📊",
    layout="wide"
)


# =========================================================
# LOGIN FUNCTION
# =========================================================

def login_user(username, password):

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT username, role, employee_id
        FROM login
        WHERE username = %s
        AND password = %s
    """

    cursor.execute(query, (username, password))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user


# =========================================================
# EMPLOYEE FUNCTIONS
# =========================================================

def get_all_employees():

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT
            employee_id,
            Full_name,
            gender,
            department,
            designation,
            email,
            phone,
            join_date,
            salary
        FROM employees
        ORDER BY employee_id
    """

    cursor.execute(query)

    employees = cursor.fetchall()

    cursor.close()
    conn.close()

    return employees


def add_employee(
    employee_id,
    full_name,
    gender,
    department,
    designation,
    email,
    phone,
    join_date,
    salary
):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        INSERT INTO employees
        (
            employee_id,
            Full_name,
            gender,
            department,
            designation,
            email,
            phone,
            join_date,
            salary
        )
        VALUES
        (%s, %s, %s, %s, %s, %s, %s, %s, %s)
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

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()


def delete_employee(employee_id):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        DELETE FROM employees
        WHERE employee_id = %s
    """

    cursor.execute(query, (employee_id,))

    conn.commit()

    deleted = cursor.rowcount

    cursor.close()
    conn.close()

    return deleted


def get_employee_profile(employee_id):

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT
            employee_id,
            Full_name,
            gender,
            department,
            designation,
            email,
            phone,
            join_date,
            salary
        FROM employees
        WHERE employee_id = %s
    """

    cursor.execute(query, (employee_id,))

    employee = cursor.fetchone()

    cursor.close()
    conn.close()

    return employee


# =========================================================
# ATTENDANCE FUNCTIONS
# =========================================================

def get_all_attendance():

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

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

    cursor.close()
    conn.close()

    return records


def get_employee_attendance(employee_id):

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT
            employee_id,
            attendance_date,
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

    cursor.close()
    conn.close()

    return records


# =========================================================
# CHECK-IN
# =========================================================

def employee_check_in(employee_id):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT attendance_id
        FROM attendance
        WHERE employee_id = %s
        AND attendance_date = CURDATE()
    """

    cursor.execute(query, (employee_id,))

    existing = cursor.fetchone()

    if existing:

        cursor.close()
        conn.close()

        return False, "You have already checked in today."

    query = """
        INSERT INTO attendance
        (
            employee_id,
            attendance_date,
            check_in,
            status
        )
        VALUES
        (
            %s,
            CURDATE(),
            CURTIME(),
            'Present'
        )
    """

    cursor.execute(query, (employee_id,))

    conn.commit()

    cursor.close()
    conn.close()

    return True, "Check-in successful."


# =========================================================
# CHECK-OUT
# =========================================================

def employee_check_out(employee_id):

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT
            attendance_id,
            check_in
        FROM attendance
        WHERE employee_id = %s
        AND attendance_date = CURDATE()
    """

    cursor.execute(query, (employee_id,))

    record = cursor.fetchone()

    if not record:

        cursor.close()
        conn.close()

        return False, "Please check in first."

    if record["check_in"] is None:

        cursor.close()
        conn.close()

        return False, "Check-in record not found."

    query = """
        UPDATE attendance
        SET
            check_out = CURTIME(),

            working_hours =
                ROUND(
                    TIME_TO_SEC(
                        TIMEDIFF(
                            CURTIME(),
                            check_in
                        )
                    ) / 3600,
                    2
                ),

            status =
                CASE
                    WHEN TIME_TO_SEC(
                        TIMEDIFF(
                            CURTIME(),
                            check_in
                        )
                    ) / 3600 > 8
                    THEN 'Overtime'

                    ELSE 'Present'
                END

        WHERE attendance_id = %s
    """

    cursor.execute(
        query,
        (record["attendance_id"],)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return True, "Check-out successful."


# =========================================================
# EMPLOYEE PRODUCTIVITY
# =========================================================

def get_employee_productivity(employee_id):

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT

            COUNT(*) AS total_days,

            SUM(
                CASE
                    WHEN status IN ('Present', 'Overtime')
                    THEN 1
                    ELSE 0
                END
            ) AS present_days,

            SUM(
                CASE
                    WHEN check_in > '09:15:00'
                    THEN 1
                    ELSE 0
                END
            ) AS late_entries,

            COALESCE(
                SUM(working_hours),
                0
            ) AS total_working_hours,

            COALESCE(
                SUM(
                    CASE
                        WHEN working_hours > 8
                        THEN working_hours - 8
                        ELSE 0
                    END
                ),
                0
            ) AS overtime_hours

        FROM attendance

        WHERE employee_id = %s
        AND attendance_date IS NOT NULL
    """

    cursor.execute(query, (employee_id,))

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result


# =========================================================
# MONTHLY REPORT
# =========================================================

def get_monthly_report(month, year):

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT
            e.employee_id,
            e.Full_name,
            e.department,

            COUNT(a.attendance_id) AS total_days,

            SUM(
                CASE
                    WHEN a.status IN ('Present', 'Overtime')
                    THEN 1
                    ELSE 0
                END
            ) AS present_days,

            SUM(
                CASE
                    WHEN a.check_in > '09:15:00'
                    THEN 1
                    ELSE 0
                END
            ) AS late_entries,

            COALESCE(
                SUM(a.working_hours),
                0
            ) AS total_working_hours,

            COALESCE(
                SUM(
                    CASE
                        WHEN a.working_hours > 8
                        THEN a.working_hours - 8
                        ELSE 0
                    END
                ),
                0
            ) AS overtime_hours

        FROM employees e

        LEFT JOIN attendance a
            ON e.employee_id = a.employee_id
            AND MONTH(a.attendance_date) = %s
            AND YEAR(a.attendance_date) = %s

        GROUP BY
            e.employee_id,
            e.Full_name,
            e.department

        ORDER BY
            e.employee_id
    """

    cursor.execute(query, (month, year))

    records = cursor.fetchall()

    cursor.close()
    conn.close()

    for record in records:

        total_days = record["total_days"] or 0
        present_days = record["present_days"] or 0

        if total_days > 0:

            record["attendance_percentage"] = round(
                (present_days / total_days) * 100,
                2
            )

        else:

            record["attendance_percentage"] = 0

    return records


# =========================================================
# HR ANALYTICS
# =========================================================

def get_hr_analytics():

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    # -----------------------------------------------------
    # Employee attendance analytics
    # -----------------------------------------------------

    query = """
        SELECT
            e.employee_id,
            e.Full_name,

            COUNT(a.attendance_id) AS total_days,

            SUM(
                CASE
                    WHEN a.status IN ('Present', 'Overtime')
                    THEN 1
                    ELSE 0
                END
            ) AS present_days,

            SUM(
                CASE
                    WHEN a.check_in > '09:15:00'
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
                ),
                0
            ) AS overtime_hours

        FROM employees e

        LEFT JOIN attendance a
            ON e.employee_id = a.employee_id

        GROUP BY
            e.employee_id,
            e.Full_name

        ORDER BY
            e.employee_id
    """

    cursor.execute(query)

    employee_data = cursor.fetchall()

    # -----------------------------------------------------
    # Today's summary
    # -----------------------------------------------------

    query = """
        SELECT

            COUNT(*) AS total_today,

            SUM(
                CASE
                    WHEN status IN ('Present', 'Overtime')
                    THEN 1
                    ELSE 0
                END
            ) AS present_today,

            SUM(
                CASE
                    WHEN check_in > '09:15:00'
                    THEN 1
                    ELSE 0
                END
            ) AS late_today,

            COALESCE(
                SUM(
                    CASE
                        WHEN working_hours > 8
                        THEN working_hours - 8
                        ELSE 0
                    END
                ),
                0
            ) AS overtime_today

        FROM attendance

        WHERE attendance_date = CURDATE()
    """

    cursor.execute(query)

    today_data = cursor.fetchone()

    # -----------------------------------------------------
    # Monthly trend
    # -----------------------------------------------------

    query = """
        SELECT
            DATE_FORMAT(
                attendance_date,
                '%Y-%m'
            ) AS month,

            COUNT(*) AS attendance_records,

            SUM(
                CASE
                    WHEN status IN ('Present', 'Overtime')
                    THEN 1
                    ELSE 0
                END
            ) AS present_days

        FROM attendance

        GROUP BY
            DATE_FORMAT(
                attendance_date,
                '%Y-%m'
            )

        ORDER BY
            month
    """

    cursor.execute(query)

    monthly_data = cursor.fetchall()

    cursor.close()
    conn.close()

    return (
        employee_data,
        today_data,
        monthly_data
    )


# =========================================================
# LOGIN PAGE
# =========================================================

if "user" not in st.session_state:

    st.title(
        "📊 Employee Attendance & Productivity Tracker"
    )

    st.subheader(
        "HR Attendance Management System"
    )

    st.write(
        "Please login to continue."
    )

    st.divider()

    username = st.text_input(
        "Username"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button(
        "Login",
        type="primary"
    ):

        if not username or not password:

            st.warning(
                "Please enter username and password."
            )

        else:

            try:

                user = login_user(
                    username,
                    password
                )

                if user:

                    st.session_state.user = user

                    st.success(
                        "Login successful!"
                    )

                    st.rerun()

                else:

                    st.error(
                        "Invalid username or password."
                    )

            except Exception as e:

                st.error(
                    f"Database Error: {e}"
                )


# =========================================================
# AFTER LOGIN
# =========================================================

else:

    user = st.session_state.user


    # =====================================================
    # SIDEBAR
    # =====================================================

    st.sidebar.title(
        "📊 Attendance Tracker"
    )

    st.sidebar.write(
        f"**User:** {user['username']}"
    )

    st.sidebar.write(
        f"**Role:** {user['role']}"
    )

    st.sidebar.divider()


    # =====================================================
    # HR NAVIGATION
    # =====================================================

    if user["role"].upper() == "HR":

        menu = st.sidebar.radio(
            "Navigation",
            [
                "🏠 Dashboard",
                "👥 Employee Management",
                "🕐 Attendance",
                "📊 Reports"
            ]
        )


    # =====================================================
    # EMPLOYEE NAVIGATION
    # =====================================================

    else:

        menu = st.sidebar.radio(
            "Navigation",
            [
                "🏠 My Dashboard",
                "👤 My Profile",
                "🕐 My Attendance",
                "📊 My Productivity"
            ]
        )


    # =====================================================
    # LOGOUT
    # =====================================================

    st.sidebar.divider()

    if st.sidebar.button(
        "🚪 Logout"
    ):

        del st.session_state.user

        st.rerun()


    # =====================================================
    # HR DASHBOARD
    # =====================================================

    if (
        user["role"].upper() == "HR"
        and menu == "🏠 Dashboard"
    ):

        st.title(
            "👨‍💼 HR Analytics Dashboard"
        )

        st.success(
            "Welcome HR! You have full access."
        )

        try:

            employees = get_all_employees()

            total_employees = len(employees)

            (
                employee_data,
                today_data,
                monthly_data
            ) = get_hr_analytics()


            # =============================================
            # TODAY'S VALUES
            # =============================================

            present_today = (
                today_data["present_today"] or 0
            )

            late_today = (
                today_data["late_today"] or 0
            )

            overtime_today = float(
                today_data["overtime_today"] or 0
            )


            # =============================================
            # TOP METRICS
            # =============================================

            st.subheader(
                "📌 Today's Overview"
            )

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.metric(
                    "Total Employees",
                    total_employees
                )

            with col2:

                st.metric(
                    "Present Today",
                    present_today
                )

            with col3:

                st.metric(
                    "Late Today",
                    late_today
                )

            with col4:

                st.metric(
                    "Overtime Today",
                    f"{overtime_today:.2f} hrs"
                )


            st.divider()


            # =============================================
            # EMPLOYEE ANALYTICS DATAFRAME
            # =============================================

            analytics_rows = []

            for record in employee_data:

                total_days = (
                    record["total_days"] or 0
                )

                present_days = (
                    record["present_days"] or 0
                )

                if total_days > 0:

                    attendance_percentage = round(
                        (
                            present_days
                            / total_days
                        ) * 100,
                        2
                    )

                else:

                    attendance_percentage = 0


                analytics_rows.append(
                    {
                        "Employee ID":
                            record["employee_id"],

                        "Employee Name":
                            record["Full_name"],

                        "Attendance %":
                            attendance_percentage,

                        "Late Entries":
                            record["late_entries"] or 0,

                        "Overtime Hours":
                            float(
                                record["overtime_hours"] or 0
                            )
                    }
                )


            analytics_df = pd.DataFrame(
                analytics_rows
            )


            # =============================================
            # CHART 1 - ATTENDANCE %
            # =============================================

            st.subheader(
                "📊 Attendance Percentage by Employee"
            )

            if not analytics_df.empty:

                attendance_chart = (
                    analytics_df[
                        [
                            "Employee Name",
                            "Attendance %"
                        ]
                    ]
                    .set_index("Employee Name")
                )

                st.bar_chart(
                    attendance_chart
                )

            else:

                st.info(
                    "No attendance data available."
                )


            # =============================================
            # CHART 2 - OVERTIME
            # =============================================

            st.subheader(
                "⏰ Overtime Hours by Employee"
            )

            if not analytics_df.empty:

                overtime_chart = (
                    analytics_df[
                        [
                            "Employee Name",
                            "Overtime Hours"
                        ]
                    ]
                    .set_index("Employee Name")
                )

                st.bar_chart(
                    overtime_chart
                )

            else:

                st.info(
                    "No overtime data available."
                )


            # =============================================
            # CHART 3 - LATE ENTRIES
            # =============================================

            st.subheader(
                "⚠️ Late Entries by Employee"
            )

            if not analytics_df.empty:

                late_chart = (
                    analytics_df[
                        [
                            "Employee Name",
                            "Late Entries"
                        ]
                    ]
                    .set_index("Employee Name")
                )

                st.bar_chart(
                    late_chart
                )

            else:

                st.info(
                    "No late-entry data available."
                )


            # =============================================
            # CHART 4 - MONTHLY TREND
            # =============================================

            st.subheader(
                "📈 Monthly Attendance Trend"
            )

            if monthly_data:

                monthly_df = pd.DataFrame(
                    monthly_data
                )

                monthly_df = monthly_df[
                    [
                        "month",
                        "present_days"
                    ]
                ]

                monthly_df = monthly_df.set_index(
                    "month"
                )

                st.line_chart(
                    monthly_df
                )

            else:

                st.info(
                    "No monthly attendance data available."
                )


            # =============================================
            # FULL ANALYTICS TABLE
            # =============================================

            st.subheader(
                "📋 Employee Analytics Summary"
            )

            if not analytics_df.empty:

                display_df = analytics_df.copy()

                display_df[
                    "Attendance %"
                ] = display_df[
                    "Attendance %"
                ].apply(
                    lambda x: f"{x:.2f}%"
                )

                display_df[
                    "Overtime Hours"
                ] = display_df[
                    "Overtime Hours"
                ].round(2)

                st.dataframe(
                    display_df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "No employee analytics available."
                )


        except Exception as e:

            st.error(
                f"Database Error: {e}"
            )


    # =====================================================
    # HR EMPLOYEE MANAGEMENT
    # =====================================================

    elif (
        user["role"].upper() == "HR"
        and menu == "👥 Employee Management"
    ):

        st.title(
            "👥 Employee Management"
        )

        tab1, tab2, tab3 = st.tabs(
            [
                "View Employees",
                "Add Employee",
                "Delete Employee"
            ]
        )


        # -------------------------------------------------
        # VIEW EMPLOYEES
        # -------------------------------------------------

        with tab1:

            st.subheader(
                "All Employees"
            )

            try:

                employees = get_all_employees()

                if employees:

                    st.dataframe(
                        employees,
                        use_container_width=True,
                        hide_index=True
                    )

                else:

                    st.info(
                        "No employees found."
                    )

            except Exception as e:

                st.error(
                    f"Database Error: {e}"
                )


        # -------------------------------------------------
        # ADD EMPLOYEE
        # -------------------------------------------------

        with tab2:

            st.subheader(
                "Add New Employee"
            )

            with st.form(
                "add_employee_form"
            ):

                employee_id = st.text_input(
                    "Employee ID"
                )

                full_name = st.text_input(
                    "Full Name"
                )

                gender = st.selectbox(
                    "Gender",
                    [
                        "Male",
                        "Female",
                        "Other"
                    ]
                )

                department = st.text_input(
                    "Department"
                )

                designation = st.text_input(
                    "Designation"
                )

                email = st.text_input(
                    "Email"
                )

                phone = st.text_input(
                    "Phone"
                )

                join_date = st.date_input(
                    "Join Date"
                )

                salary = st.number_input(
                    "Salary",
                    min_value=0.0,
                    step=1000.0
                )

                submitted = st.form_submit_button(
                    "➕ Add Employee"
                )

                if submitted:

                    if (
                        not employee_id
                        or not full_name
                        or not department
                        or not designation
                    ):

                        st.warning(
                            "Please fill all required fields."
                        )

                    else:

                        try:

                            add_employee(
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

                            st.success(
                                "Employee added successfully!"
                            )

                        except Exception as e:

                            st.error(
                                f"Error: {e}"
                            )


        # -------------------------------------------------
        # DELETE EMPLOYEE
        # -------------------------------------------------

        with tab3:

            st.subheader(
                "Delete Employee"
            )

            employee_id = st.text_input(
                "Enter Employee ID",
                key="delete_employee_id"
            )

            if st.button(
                "🗑️ Delete Employee"
            ):

                if not employee_id:

                    st.warning(
                        "Please enter Employee ID."
                    )

                else:

                    try:

                        deleted = delete_employee(
                            employee_id
                        )

                        if deleted:

                            st.success(
                                "Employee deleted successfully!"
                            )

                        else:

                            st.warning(
                                "Employee not found."
                            )

                    except Exception as e:

                        st.error(
                            f"Error: {e}"
                        )


    # =====================================================
    # HR ATTENDANCE
    # =====================================================

    elif (
        user["role"].upper() == "HR"
        and menu == "🕐 Attendance"
    ):

        st.title(
            "🕐 Attendance Management"
        )

        st.subheader(
            "All Employee Attendance"
        )

        try:

            records = get_all_attendance()

            if records:

                st.dataframe(
                    records,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "No attendance records found."
                )

        except Exception as e:

            st.error(
                f"Database Error: {e}"
            )


    # =====================================================
    # HR MONTHLY REPORTS
    # =====================================================

    elif (
        user["role"].upper() == "HR"
        and menu == "📊 Reports"
    ):

        st.title(
            "📊 Monthly Attendance Reports"
        )

        st.write(
            "Generate employee attendance and productivity reports by month."
        )

        st.divider()


        col1, col2 = st.columns(2)

        with col1:

            month = st.selectbox(
                "Select Month",
                options=list(range(1, 13)),
                format_func=lambda x: f"{x:02d}"
            )

        with col2:

            year = st.number_input(
                "Select Year",
                min_value=2020,
                max_value=2100,
                value=2026,
                step=1
            )


        if st.button(
            "📊 Generate Monthly Report",
            type="primary"
        ):

            try:

                records = get_monthly_report(
                    month,
                    year
                )

                if records:

                    st.success(
                        f"Monthly report generated for "
                        f"{month:02d}/{year}"
                    )


                    # =====================================
                    # SUMMARY
                    # =====================================

                    total_employees = len(records)

                    total_present_days = sum(
                        record["present_days"] or 0
                        for record in records
                    )

                    total_late_entries = sum(
                        record["late_entries"] or 0
                        for record in records
                    )

                    total_working_hours = sum(
                        float(
                            record["total_working_hours"] or 0
                        )
                        for record in records
                    )

                    total_overtime_hours = sum(
                        float(
                            record["overtime_hours"] or 0
                        )
                        for record in records
                    )

                    employees_with_attendance = sum(
                        1
                        for record in records
                        if (record["total_days"] or 0) > 0
                    )

                    if employees_with_attendance > 0:

                        average_attendance = sum(
                            record["attendance_percentage"]
                            for record in records
                        ) / employees_with_attendance

                    else:

                        average_attendance = 0


                    st.subheader(
                        "📌 Monthly Summary"
                    )

                    col1, col2, col3 = st.columns(3)

                    with col1:

                        st.metric(
                            "Total Employees",
                            total_employees
                        )

                    with col2:

                        st.metric(
                            "Employees with Attendance",
                            employees_with_attendance
                        )

                    with col3:

                        st.metric(
                            "Average Attendance",
                            f"{average_attendance:.2f}%"
                        )


                    col4, col5, col6 = st.columns(3)

                    with col4:

                        st.metric(
                            "Present Days",
                            total_present_days
                        )

                    with col5:

                        st.metric(
                            "Late Entries",
                            total_late_entries
                        )

                    with col6:

                        st.metric(
                            "Overtime Hours",
                            f"{total_overtime_hours:.2f}"
                        )


                    st.divider()


                    # =====================================
                    # EMPLOYEE REPORT
                    # =====================================

                    st.subheader(
                        "👥 Employee-wise Monthly Report"
                    )

                    report_data = []

                    for record in records:

                        report_data.append(
                            {
                                "Employee ID":
                                    record["employee_id"],

                                "Name":
                                    record["Full_name"],

                                "Department":
                                    record["department"],

                                "Total Days":
                                    record["total_days"] or 0,

                                "Present Days":
                                    record["present_days"] or 0,

                                "Attendance %":
                                    f"{record['attendance_percentage']:.2f}%",

                                "Late Entries":
                                    record["late_entries"] or 0,

                                "Working Hours":
                                    round(
                                        float(
                                            record[
                                                "total_working_hours"
                                            ] or 0
                                        ),
                                        2
                                    ),

                                "Overtime Hours":
                                    round(
                                        float(
                                            record[
                                                "overtime_hours"
                                            ] or 0
                                        ),
                                        2
                                    )
                            }
                        )


                    st.dataframe(
                        report_data,
                        use_container_width=True,
                        hide_index=True
                    )


                    # =====================================
                    # DOWNLOAD CSV
                    # =====================================

                    df = pd.DataFrame(
                        report_data
                    )

                    csv_data = df.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        label="⬇️ Download Monthly Report",
                        data=csv_data,
                        file_name=(
                            f"attendance_report_"
                            f"{month:02d}_{year}.csv"
                        ),
                        mime="text/csv"
                    )


                else:

                    st.warning(
                        "No employees found."
                    )


            except Exception as e:

                st.error(
                    f"Database Error: {e}"
                )


    # =====================================================
    # EMPLOYEE DASHBOARD
    # =====================================================

    elif (
        user["role"].upper() != "HR"
        and menu == "🏠 My Dashboard"
    ):

        st.title(
            "👤 Employee Dashboard"
        )

        st.success(
            f"Welcome {user['username']}!"
        )

        employee_id = user["employee_id"]

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Employee ID",
                employee_id
            )

        with col2:

            st.metric(
                "Role",
                "Employee"
            )


    # =====================================================
    # EMPLOYEE PROFILE
    # =====================================================

    elif (
        user["role"].upper() != "HR"
        and menu == "👤 My Profile"
    ):

        st.title(
            "👤 My Profile"
        )

        employee_id = user["employee_id"]

        try:

            employee = get_employee_profile(
                employee_id
            )

            if employee:

                col1, col2 = st.columns(2)

                with col1:

                    st.write(
                        f"**Employee ID:** "
                        f"{employee['employee_id']}"
                    )

                    st.write(
                        f"**Full Name:** "
                        f"{employee['Full_name']}"
                    )

                    st.write(
                        f"**Gender:** "
                        f"{employee['gender']}"
                    )

                    st.write(
                        f"**Department:** "
                        f"{employee['department']}"
                    )

                    st.write(
                        f"**Designation:** "
                        f"{employee['designation']}"
                    )

                with col2:

                    st.write(
                        f"**Email:** "
                        f"{employee['email']}"
                    )

                    st.write(
                        f"**Phone:** "
                        f"{employee['phone']}"
                    )

                    st.write(
                        f"**Join Date:** "
                        f"{employee['join_date']}"
                    )

                    st.write(
                        f"**Salary:** "
                        f"{employee['salary']}"
                    )

            else:

                st.warning(
                    "Employee profile not found."
                )

        except Exception as e:

            st.error(
                f"Database Error: {e}"
            )


    # =====================================================
    # EMPLOYEE ATTENDANCE
    # =====================================================

    elif (
        user["role"].upper() != "HR"
        and menu == "🕐 My Attendance"
    ):

        st.title(
            "🕐 My Attendance"
        )

        employee_id = user["employee_id"]


        # -------------------------------------------------
        # CHECK-IN / CHECK-OUT
        # -------------------------------------------------

        st.subheader(
            "Today's Attendance"
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "🟢 Check In",
                use_container_width=True
            ):

                try:

                    success, message = employee_check_in(
                        employee_id
                    )

                    if success:

                        st.success(message)

                    else:

                        st.warning(message)

                except Exception as e:

                    st.error(
                        f"Database Error: {e}"
                    )


        with col2:

            if st.button(
                "🔴 Check Out",
                use_container_width=True
            ):

                try:

                    success, message = employee_check_out(
                        employee_id
                    )

                    if success:

                        st.success(message)

                    else:

                        st.warning(message)

                except Exception as e:

                    st.error(
                        f"Database Error: {e}"
                    )


        st.divider()


        # -------------------------------------------------
        # ATTENDANCE HISTORY
        # -------------------------------------------------

        st.subheader(
            "My Attendance History"
        )

        try:

            records = get_employee_attendance(
                employee_id
            )

            if records:

                st.dataframe(
                    records,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "No attendance records found."
                )

        except Exception as e:

            st.error(
                f"Database Error: {e}"
            )


    # =====================================================
    # EMPLOYEE PRODUCTIVITY
    # =====================================================

    elif (
        user["role"].upper() != "HR"
        and menu == "📊 My Productivity"
    ):

        st.title(
            "📊 My Productivity"
        )

        employee_id = user["employee_id"]

        try:

            data = get_employee_productivity(
                employee_id
            )

            total_days = data["total_days"] or 0

            present_days = data["present_days"] or 0

            late_entries = data["late_entries"] or 0

            total_working_hours = (
                data["total_working_hours"] or 0
            )

            overtime_hours = (
                data["overtime_hours"] or 0
            )


            # =========================================
            # ATTENDANCE PERCENTAGE
            # =========================================

            if total_days > 0:

                attendance_percentage = (
                    present_days / total_days
                ) * 100

            else:

                attendance_percentage = 0


            # =========================================
            # AVERAGE WORKING HOURS
            # =========================================

            if total_days > 0:

                average_working_hours = (
                    total_working_hours / total_days
                )

            else:

                average_working_hours = 0


            # =========================================
            # METRICS
            # =========================================

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Attendance %",
                    f"{attendance_percentage:.2f}%"
                )

            with col2:

                st.metric(
                    "Present Days",
                    present_days
                )

            with col3:

                st.metric(
                    "Late Entries",
                    late_entries
                )


            col4, col5, col6 = st.columns(3)

            with col4:

                st.metric(
                    "Working Hours",
                    f"{total_working_hours:.2f}"
                )

            with col5:

                st.metric(
                    "Overtime Hours",
                    f"{overtime_hours:.2f}"
                )

            with col6:

                st.metric(
                    "Avg. Working Hours",
                    f"{average_working_hours:.2f}"
                )


            st.divider()


            # =========================================
            # PRODUCTIVITY SUMMARY
            # =========================================

            st.subheader(
                "📋 Productivity Summary"
            )

            productivity_data = {

                "Metric": [
                    "Total Attendance Days",
                    "Present Days",
                    "Attendance Percentage",
                    "Late Entries",
                    "Total Working Hours",
                    "Average Working Hours",
                    "Overtime Hours"
                ],

                "Value": [
                    total_days,
                    present_days,
                    f"{attendance_percentage:.2f}%",
                    late_entries,
                    f"{total_working_hours:.2f}",
                    f"{average_working_hours:.2f}",
                    f"{overtime_hours:.2f}"
                ]
            }

            st.table(
                productivity_data
            )


            # =========================================
            # PRODUCTIVITY STATUS
            # =========================================

            st.subheader(
                "📈 Productivity Status"
            )

            if attendance_percentage >= 90:

                st.success(
                    "Excellent attendance! Keep it up."
                )

            elif attendance_percentage >= 75:

                st.info(
                    "Good attendance. Try to maintain consistency."
                )

            else:

                st.warning(
                    "Attendance is below 75%. Improvement is recommended."
                )


        except Exception as e:

            st.error(
                f"Database Error: {e}"
            )