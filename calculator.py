import logging
from collections import Counter

# Configure logging
logging.basicConfig(
    filename="error_log.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidNumberError(Exception):
    pass


class DivisionByZeroError(Exception):
    pass


class Calculator:

    HISTORY_FILE = "calculation_history.txt"

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise DivisionByZeroError("Cannot divide by zero.")
        return a / b

    def save_history(self, expression):
        with open(self.HISTORY_FILE, "a") as file:
            file.write(expression + "\n")

    def view_history(self):
        try:
            with open(self.HISTORY_FILE, "r") as file:
                data = file.read()

                if data.strip():
                    print("\n===== CALCULATION HISTORY =====")
                    print(data)
                else:
                    print("No calculations found.")

        except FileNotFoundError:
            print("History file not found.")

    def view_errors(self):
        try:
            with open("error_log.log", "r") as file:
                content = file.read()

                if content.strip():
                    print("\n===== ERROR REPORT =====")
                    print(content)
                else:
                    print("No errors recorded.")

        except FileNotFoundError:
            print("Error log file not found.")

    def analytics_report(self):

        total_calculations = 0

        try:
            with open(self.HISTORY_FILE, "r") as file:
                total_calculations = len(file.readlines())
        except FileNotFoundError:
            pass

        error_types = []

        try:
            with open("error_log.log", "r") as file:
                for line in file:
                    if "DivisionByZeroError" in line:
                        error_types.append("DivisionByZeroError")
                    elif "InvalidNumberError" in line:
                        error_types.append("InvalidNumberError")
                    else:
                        error_types.append("OtherError")
        except FileNotFoundError:
            pass

        total_errors = len(error_types)

        most_common = "None"

        if error_types:
            most_common = Counter(error_types).most_common(1)[0][0]

        report = f"""
===== ANALYTICS REPORT =====

Total Calculations : {total_calculations}
Total Errors       : {total_errors}
Most Common Error  : {most_common}
"""

        print(report)

        with open("report.txt", "w") as file:
            file.write(report)


def get_number(message):

    value = input(message)

    try:
        return float(value)

    except ValueError:
        raise InvalidNumberError("Only numeric values are allowed.")


def main():

    calculator = Calculator()

    while True:

        print("\n===== SECURE CALCULATOR PRO =====")
        print("1. Perform Calculation")
        print("2. View Calculation History")
        print("3. View Error Report")
        print("4. Generate Analytics Report")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            try:

                num1 = get_number("Enter first number: ")

                print("\nOperations")
                print("+  Addition")
                print("-  Subtraction")
                print("*  Multiplication")
                print("/  Division")

                operator = input("Choose operation: ")

                num2 = get_number("Enter second number: ")

                if operator == "+":
                    result = calculator.add(num1, num2)

                elif operator == "-":
                    result = calculator.subtract(num1, num2)

                elif operator == "*":
                    result = calculator.multiply(num1, num2)

                elif operator == "/":
                    result = calculator.divide(num1, num2)

                else:
                    raise Exception("Invalid operator selected.")

            except InvalidNumberError as e:

                print("Input Error:", e)
                logging.error(f"InvalidNumberError: {e}")

            except DivisionByZeroError as e:

                print("Math Error:", e)
                logging.error(f"DivisionByZeroError: {e}")

            except Exception as e:

                print("Error:", e)
                logging.error(str(e))

            else:

                expression = f"{num1} {operator} {num2} = {result}"
                print("Result =", result)

                calculator.save_history(expression)

            finally:

                print("Operation Completed.")

        elif choice == "2":
            calculator.view_history()

        elif choice == "3":
            calculator.view_errors()

        elif choice == "4":
            calculator.analytics_report()

        elif choice == "5":
            print("Thank you for using Secure Calculator Pro.")
            break

        else:
            print("Invalid menu choice.")


if __name__ == "__main__":
    main()