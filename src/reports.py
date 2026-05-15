"""
Generates financial reports including
total expenses, total salary, and remaining balance.
"""

import storage as storage
from config import YELLOW, ORANGE, GREEN, LIGHT_BLUE, RESET


def total_expenses():
    total = sum(expense["amount"] for expense in storage.expenses)

    salary = storage.salary_1 + storage.salary_2

    remaining = salary - total

    print(f"{LIGHT_BLUE}\n===== TOTAL EXPENSES ====={RESET}")

    print(f"Salary 1       : ₱{storage.salary_1:,.2f}")
    print(f"Salary 2       : ₱{storage.salary_2:,.2f}")
    print("-----------------------------")
    print(f"{YELLOW}Total Salary   : ₱{salary:,.2f}{RESET}")

    print(f"{ORANGE}Total Expenses : ₱{total:,.2f}{RESET}")
    print()
    print(f"{GREEN}Remaining      : ₱{remaining:,.2f}{RESET}\n")
