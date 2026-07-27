from datetime import datetime


def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty. Please try again.")


def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value >= 0:
                return value

            print("Value cannot be negative.")

        except ValueError:
            print("Please enter a valid number.")


def get_date(prompt):
    while True:
        value = input(prompt).strip()

        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value

        except ValueError:
            print("Invalid date.")
            print("Use format: YYYY-MM-DD")


def get_month(prompt):
    while True:
        value = input(prompt).strip()

        if value.isdigit() and 1 <= int(value) <= 12:
            return int(value)

        print("Please enter a month between 1 and 12.")


def get_year(prompt):
    while True:
        value = input(prompt).strip()

        if value.isdigit() and len(value) == 4:
            return int(value)

        print("Please enter a valid 4-digit year.")


def get_menu_choice(prompt, minimum, maximum):
    while True:
        try:
            choice = int(input(prompt))

            if minimum <= choice <= maximum:
                return choice

            print(
                f"Please enter a number between "
                f"{minimum} and {maximum}."
            )

        except ValueError:
            print("Please enter a number.")