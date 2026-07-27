import mysql.connector


def connect_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="My_SQL_Password",
        database="employee_tracker"
    )

    return connection
