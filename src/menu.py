"""
Displays the main menu and handles user interaction.
Connects user choices to the correct functions.
"""

from storage import load_data, save_data
from salary_manager import set_salary
from expense_manager import (
    add_expense,
    view_expenses,
    edit_expense,
    delete_menu,
)
from reports import total_expenses
from config import GREEN, RED, RESET


def menu():
    load_data()

    while True:
        print("1. Set Salary")
        print("2. Add Expense")
        print("3. View Expenses")
        print("4. Edit Expense")
        print("5. Total Expenses")
        print("6. Delete")
        print(f"{RED}7. Exit{RESET}")
        print(" ")

        choice = input("Choose an option: ")
        print("-----------------------------")

        if choice == "1":
            set_salary()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            view_expenses()

        elif choice == "4":
            edit_expense()

        elif choice == "5":
            total_expenses()

        elif choice == "6":
            delete_menu()

        elif choice == "7":
            save_data()

            print(f"\n{GREEN}Thank you for using Smart Expense Tracker!{RESET}")

            break

        else:
            print(f"\n{RED}Invalid choice.{RESET}\n")
