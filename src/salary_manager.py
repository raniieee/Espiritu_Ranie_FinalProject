"""
Handles salary-related features.
Allows the user to set single or dual salaries.
"""

from storage import save_data
import storage as storage
from config import RED, GREEN, ORANGE, LIGHT_BLUE, RESET


def set_salary():
    print(f"{LIGHT_BLUE}\n===== SET SALARY ====={RESET}")
    print("1. Single Salary")
    print("2. Two Salaries")
    print(f"{RED}0. Return{RESET}")
    print("")

    choice = input("Choose option: ")
    print("-----------------------------")

    if choice == "0":
        return

    try:
        if choice == "1":
            storage.salary_1 = float(input(f"{ORANGE}Enter Salary: {RESET}₱"))
            storage.salary_2 = 0
            print(f"{GREEN}Salary saved successfully!{RESET}\n")

        elif choice == "2":
            storage.salary_1 = float(input(f"{ORANGE}Enter Salary 1: {RESET}₱"))
            storage.salary_2 = float(input(f"{ORANGE}Enter Salary 2: {RESET}₱"))
            print(f"{GREEN}Salaries saved successfully!{RESET}\n")

        else:
            print(f"{RED}Invalid choice.{RESET}\n")
            return

        save_data()

    except ValueError:
        print(f"{RED}Invalid amount.{RESET}\n")
