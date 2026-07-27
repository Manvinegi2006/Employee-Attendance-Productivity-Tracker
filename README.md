# Employee Attendance & Productivity Tracker

A console-based **Employee Attendance & Productivity Tracker** developed using **Python and MySQL**. The project helps HR manage employee information, track attendance, calculate working hours, late entries, overtime, attendance percentage, and generate monthly productivity reports.

The system also implements **role-based access control**, providing separate dashboards and permissions for **HR** and **Employees**.

---

## 📌 Project Overview

The Employee Attendance & Productivity Tracker is designed to simplify employee attendance management and productivity analysis.

The application allows:

* HR to manage employee records and monitor attendance.
* Employees to check in and check out.
* Automatic calculation of working hours.
* Detection of late entries.
* Calculation of overtime.
* Calculation of attendance percentage.
* Generation of monthly attendance and productivity reports.
* Export of data into text files.

---

## 🎯 Objectives

* Automate employee attendance tracking.
* Reduce manual attendance calculations.
* Manage employee information using MySQL.
* Provide secure login authentication.
* Implement HR and Employee role-based access.
* Calculate working hours and overtime.
* Identify late entries.
* Generate monthly attendance reports.
* Export attendance and report information to text files.

---

## 🚀 Features

### 🔐 Authentication

* Username and password login.
* HR and Employee roles.
* Role-based dashboard access.
* Restricted access to employee information.

### 👨‍💼 HR Features

HR can:

* Add employees.
* View all employees.
* Delete employees.
* View all attendance records.
* Generate monthly reports.
* Export login information.
* Monitor attendance and overtime.

### 👨‍💻 Employee Features

Employees can:

* View their own profile.
* Check in.
* Check out.
* View their own attendance.
* View working hours.
* View attendance percentage.
* View late entries.
* View overtime.
* View monthly reports.

### 📊 Attendance & Productivity

The system calculates:

* Working hours.
* Attendance percentage.
* Late entries.
* Overtime hours.
* Total working hours.
* Monthly attendance statistics.

### 📁 File Export

The project generates:

* `login.txt`
* `attendance.txt`
* `report.txt`

---

## 🛠️ Technologies Used

| Technology             | Purpose                             |
| ---------------------- | ----------------------------------- |
| Python                 | Application development             |
| MySQL                  | Database management                 |
| mysql-connector-python | Python–MySQL connectivity           |
| VS Code                | Development environment             |
| SQL                    | Database creation and queries       |
| TXT Files              | Data/report export                  |
| Git & GitHub           | Version control and project hosting |

---

## 🗂️ Project Structure

```text
Employee_Attendance_Tracker/
│
├── main.py
├── database.py
├── login.py
├── employee.py
├── attendance.py
├── report.py
├── validation.py
│
├── login.txt
├── attendance.txt
├── report.txt
│
└── README.md
```

---

## 📄 File Description

### `main.py`

Main entry point of the application.

It:

* Starts the application.
* Handles login.
* Identifies the user's role.
* Opens the HR or Employee dashboard.

### `database.py`

Handles the connection between Python and MySQL.

### `login.py`

Handles:

* User authentication.
* Username/password verification.
* Role identification.
* Login data export.

### `employee.py`

Handles:

* Adding employees.
* Viewing employees.
* Viewing employee profiles.
* Deleting employees.

### `attendance.py`

Handles:

* Check-in.
* Check-out.
* Working-hour calculation.
* Late-entry detection.
* Attendance viewing.
* Attendance export.

### `report.py`

Handles:

* Attendance percentage.
* Late-entry calculation.
* Overtime calculation.
* Monthly reports.
* Report export.

### `validation.py`

Handles user input validation such as:

* Empty input.
* Invalid numbers.
* Invalid dates.
* Invalid months.
* Invalid years.
* Invalid menu selections.

---

## 🗄️ Database

The project uses a MySQL database named:

```sql
employee_tracker
```

### Tables

#### 1. `employees`

Stores employee information such as:

* Employee ID
* Name
* Gender
* Department
* Designation
* Email
* Phone
* Join date
* Salary

#### 2. `attendance`

Stores:

* Attendance ID
* Employee ID
* Attendance date
* Check-in time
* Check-out time
* Working hours
* Attendance status

#### 3. `login`

Stores:

* Username
* Password
* Role
* Employee ID

---

## 🔑 Role-Based Access Control

### HR

HR has access to:

```text
Add Employee
View All Employees
Delete Employee
View All Attendance
Generate Monthly Reports
Export Login Data
Logout
```

### Employee

Employees have access to:

```text
View Profile
Check In
Check Out
View My Attendance
View My Monthly Report
Logout
```

Employees cannot access HR management functions or view other employees' attendance.

---

## 📐 Calculations

### Working Hours

```text
Working Hours = Check-out Time - Check-in Time
```

### Attendance Percentage

```text
Attendance % =
(Present Days / Total Attendance Days) × 100
```

### Late Entry

The standard reporting time is:

```text
09:15 AM
```

If an employee checks in after 09:15 AM, the attendance is marked as:

```text
Late
```

### Overtime

```text
Overtime = Working Hours - 8
```

Overtime is calculated when working hours exceed 8 hours.

---

## 📋 Application Workflow

```text
Start
  │
  ▼
Login
  │
  ▼
Verify Username & Password
  │
  ▼
Check User Role
  │
  ├───────────────┐
  ▼               ▼
 HR Dashboard   Employee Dashboard
  │               │
  ▼               ▼
Employee       Profile
Management     Check-in
Attendance     Check-out
Reports        Attendance
  │             Reports
  └───────┬───────┘
          ▼
       MySQL
          │
          ▼
    TXT File Export
          │
          ▼
         Exit
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project

Open the project folder in **VS Code**.

### 3. Install Required Package

Open the VS Code terminal and run:

```bash
pip install mysql-connector-python
```

### 4. Create MySQL Database

Open MySQL and create:

```sql
CREATE DATABASE employee_tracker;
```

Then create the required:

```text
employees
attendance
login
```

tables.

### 5. Configure MySQL Connection

Open:

```text
database.py
```

Update your MySQL password:

```python
password="YOUR_MYSQL_PASSWORD"
```

---

## ▶️ How to Run

Open the VS Code terminal and run:

```bash
python main.py
```

The application will display the login screen.

Example HR login:

```text
Username: admin
Password: admin123
```

Example Employee login:

```text
Username: rahul
Password: rahul123
```

---

## 📊 Sample Operations

### Employee Check-In

The system records:

```text
Employee ID
Date
Check-in Time
Status
```

### Employee Check-Out

The system calculates:

```text
Check-out Time
Working Hours
Overtime
```

### Monthly Report

The system generates:

```text
Total Days
Present Days
Attendance Percentage
Late Entries
Overtime Hours
Total Working Hours
```

---

## 📁 Generated Files

### `login.txt`

Contains exported login/user information.

### `attendance.txt`

Contains exported attendance records.

### `report.txt`

Contains generated monthly attendance and productivity reports.

---

## 🧪 Testing

The application was tested for:

* Valid HR login.
* Valid Employee login.
* Invalid username/password.
* Employee check-in.
* Employee check-out.
* Duplicate check-in.
* Check-out without check-in.
* Employee management.
* Attendance calculation.
* Overtime calculation.
* Late-entry detection.
* Monthly report generation.
* Invalid menu input.
* Invalid date.
* Invalid month/year.
* Invalid salary input.
* TXT file export.

---

## 🔮 Future Enhancements

Possible future improvements include:

* Tkinter GUI.
* Web application using Flask or Django.
* Password hashing.
* Email notifications.
* Payroll calculation.
* Excel/PDF report generation.
* Data visualization dashboard.
* Cloud database integration.
* Biometric attendance.
* Face-recognition-based attendance.
* Admin analytics dashboard.

---

## ✅ Advantages

* Easy to use.
* Reduces manual attendance calculations.
* Provides role-based access.
* Uses MySQL for structured data storage.
* Automatically calculates productivity metrics.
* Generates monthly reports.
* Supports text-file export.
* Demonstrates practical Python and SQL skills.

---

## ⚠️ Limitations

* Console-based interface.
* Designed primarily as an academic/portfolio project.
* Requires MySQL to be configured locally.
* TXT exports are basic.
* Authentication can be further improved with password hashing.

---

## 👩‍💻 Skills Demonstrated

This project demonstrates practical knowledge of:

* Python
* MySQL
* Database Connectivity
* CRUD Operations
* File Handling
* Authentication
* Role-Based Access Control
* Input Validation
* Exception Handling
* Date and Time Handling
* Data Processing
* Report Generation
* Git & GitHub

---

## 👤 Author

**Manvi Negi**

### Project

**Employee Attendance & Productivity Tracker**

Built using **Python + MySQL + Streamlit**

---

