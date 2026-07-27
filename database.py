import mysql.connector


def connect_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Manvi@27",
        database="employee_tracker"
    )

    return connection