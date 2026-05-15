"""
Manages all expense operations such as
adding, viewing, editing, and deleting expenses.
"""

import storage as storage
from storage import save_data
from config import GREEN, RED, LIGHT_BLUE, ORANGE, RESET


def add_expense():
    print(f"{LIGHT_BLUE}\n===== ADD EXPENSE ====={RESET}")
    print("1. Bills")
    print("2. Grocery")
    print("3. Savings")
    print("4. Personal")
    print("5. Other")
    print(f"{RED}0. Return{RESET}")
    print("")

    category_choice = input(f"{ORANGE}Choose category: {RESET}")
    print("-----------------------------")

    if category_choice == "0":
        return

    category = ""
    name = ""

    if category_choice == "1":
        print(f"{LIGHT_BLUE}\n--- Bills ---{RESET}")
        print("1. Electricity")
        print("2. Water")
        print("3. Internet")
        print("4. Rent")
        print(f"{RED}0. Return{RESET}")
        print("")

        bill_choice = input(f"{ORANGE}Choose bill type: {RESET}")
        print("-----------------------------")

        if bill_choice == "0":
            return

        bills = {
            "1": "Electricity",
            "2": "Water",
            "3": "Internet",
            "4": "Rent",
        }

        name = bills.get(bill_choice, "Bills")
        category = "Bills"

    elif category_choice == "2":
        category = "Grocery"
        name = input(f"{LIGHT_BLUE}Grocery name: {RESET}")

    elif category_choice == "3":
        category = "Savings"
        name = input(f"{LIGHT_BLUE}Savings name: {RESET}")

    elif category_choice == "4":
        category = "Personal"
        name = input(f"{LIGHT_BLUE}Personal expense name: {RESET}")

    elif category_choice == "5":
        category = "Other"
        name = input(f"{LIGHT_BLUE}Expense name: {RESET}")

    else:
        print(f"{RED}Invalid choice.{RESET}\n")
        return

    try:
        amount = float(input(f"{RED}Amount: {RESET}₱"))

    except ValueError:
        print(f"{RED}Invalid amount.{RESET}\n")
        return

    expense = {
        "name": name,
        "amount": amount,
        "category": category,
    }

    storage.expenses.append(expense)

    save_data()

    print(f"\n{GREEN}Expense added successfully!{RESET}\n")


def view_expenses():
    print(f"{LIGHT_BLUE}\n===== ALL EXPENSES ====={RESET}")
    print()

    if not storage.expenses:
        print(f"{RED}No expenses yet.{RESET}\n")
        return

    for index, expense in enumerate(storage.expenses, start=1):
        print(
            f"{index}. "
            f"{expense['name']} "
            f"({expense['category']}) "
            f"- ₱{expense['amount']:,.2f}"
        )
        print("-" * 35)
    print()
    print(f"{LIGHT_BLUE}==================================={RESET}\n")


def edit_expense():
    print(f"{LIGHT_BLUE}\n===== EDIT EXPENSE ====={RESET}")

    if not storage.expenses:
        print(f"{RED}No expenses to edit.{RESET}\n")
        return

    for index, expense in enumerate(storage.expenses, start=1):
        print(
            f"{index}. "
            f"{expense['name']} "
            f"({expense['category']}) "
            f"- ₱{expense['amount']:,.2f}"
        )

    print(f"{RED}0. Return{RESET}")
    print(" ")

    choice = input(f"{RED}\nChoose expense number to edit: {RESET}")
    print("-----------------------------")

    if choice == "0":
        return

    try:
        choice = int(choice)

        if 1 <= choice <= len(storage.expenses):
            expense = storage.expenses[choice - 1]

            print("\n1. Edit Category")
            print("2. Edit Amount")
            print(f"{RED}0. Return{RESET}")

            edit_choice = input(f"{ORANGE}Choose option: {RESET}")

            # ---------- EDIT CATEGORY ----------
            if edit_choice == "1":
                print("\n1. Bills")
                print("2. Grocery")
                print("3. Savings")
                print("4. Personal")
                print("5. Other")
                print(f"{RED}0. Return{RESET}")

                category_choice = input(f"{ORANGE}Choose new category: {RESET}")

                if category_choice == "0":
                    return

                # ----- BILLS -----
                if category_choice == "1":
                    print("\n1. Electricity")
                    print("2. Water")
                    print("3. Internet")
                    print("4. Rent")
                    print(f"{RED}0. Return{RESET}")

                    bill_choice = input(f"{ORANGE}Choose bill type: {RESET}")

                    bills = {
                        "1": "Electricity",
                        "2": "Water",
                        "3": "Internet",
                        "4": "Rent",
                    }

                    if bill_choice == "0":
                        return

                    elif bill_choice in bills:
                        expense["category"] = "Bills"
                        expense["name"] = bills[bill_choice]

                    else:
                        print(f"{RED}Invalid option.{RESET}\n")
                        return

                elif category_choice == "2":
                    expense["category"] = "Grocery"
                    expense["name"] = input("Grocery name: ")

                elif category_choice == "3":
                    expense["category"] = "Savings"
                    expense["name"] = input("Savings name: ")

                elif category_choice == "4":
                    expense["category"] = "Personal"
                    expense["name"] = input("Personal expense name: ")

                elif category_choice == "5":
                    expense["category"] = "Other"
                    expense["name"] = input("Expense name: ")

                else:
                    print(f"{RED}Invalid category.{RESET}\n")
                    return

                save_data()

                print(f"{GREEN}Category updated successfully!{RESET}\n")

            # ---------- EDIT AMOUNT ----------
            elif edit_choice == "2":
                new_amount = float(input(f"{ORANGE}Enter new amount: {RESET}₱"))

                expense["amount"] = new_amount

                save_data()

                print(f"{GREEN}Expense updated successfully!{RESET}\n")

            # ---------- RETURN ----------
            elif edit_choice == "0":
                return

            else:
                print(f"{RED}Invalid option.{RESET}\n")
        else:
            print(f"{RED}Invalid selection.{RESET}\n")

    except ValueError:
        print(f"{RED}Invalid input.{RESET}\n")


def delete_expense():
    print(f"{RED}\n===== DELETE EXPENSE ====={RESET}")

    if not storage.expenses:
        print(f"{RED}No expenses to delete.{RESET}\n")
        return

    for index, expense in enumerate(storage.expenses, start=1):
        print(
            f"{index}. "
            f"{expense['name']} "
            f"({expense['category']}) "
            f"- ₱{expense['amount']:,.2f}"
        )

    print(f"{RED}0. Return{RESET}")
    print(" ")
    print("(you can choose multiple by separating them with commas)")

    choices = input("\nEnter expense numbers to delete: ")

    if choices == "0":
        return

    try:
        indexes = [int(choice.strip()) for choice in choices.split(",")]

        invalid = [i for i in indexes if i < 1 or i > len(storage.expenses)]

        if invalid:
            print(f"{RED}Invalid selection.{RESET}\n")
            return

        print(f"{ORANGE}\nYou are about to delete:{RESET}")

        for i in indexes:
            expense = storage.expenses[i - 1]

            print(f"{GREEN}- {expense['name']} {RESET} (₱{expense['amount']:,.2f})")

        confirm = input(f"{RED}\nConfirm delete? (y/n): {RESET}")

        if confirm.lower() != "y":
            print(f"{ORANGE}Cancelled.\n{RESET}")
            return

        # delete from highest index first
        for i in sorted(indexes, reverse=True):
            storage.expenses.pop(i - 1)

        save_data()

        print(f"{GREEN}Selected expenses deleted successfully!{RESET}\n")

    except ValueError:
        print(f"{RED}Invalid input.{RESET}\n")


def delete_all_expenses():
    print(f"{RED}\n===== DELETE ALL EXPENSES ====={RESET}")

    if not storage.expenses:
        print(f"{RED}No expenses to delete.{RESET}\n")
        return

    confirm = input(f"{RED}Delete all expenses? (y/n): {RESET}")

    if confirm.lower() == "y":
        storage.expenses.clear()

        save_data()

        print(f"{GREEN}All expenses deleted successfully!{RESET}\n")

    else:
        print(f"{ORANGE}Cancelled.\n{RESET}")


def delete_all():
    print(f"{RED}\n===== DELETE ALL DATA ====={RESET}")

    confirm = input(f"{RED}Delete ALL expenses and salaries? (y/n): {RESET}")

    if confirm.lower() == "y":
        storage.expenses.clear()

        storage.salary_1 = 0
        storage.salary_2 = 0

        save_data()

        print(f"{GREEN}All data deleted successfully!{RESET}\n")

    else:
        print(f"{ORANGE}Cancelled.\n{RESET}")


def delete_menu():
    while True:
        print(f"{RED}\n===== DELETE MENU ====={RESET}")
        print("1. Delete Expense")
        print("2. Delete All Expenses")
        print("3. Delete All")

        print(f"{RED}0. Return{RESET}")
        print(" ")

        choice = input("Choose option: ")

        if choice == "1":
            delete_expense()

        elif choice == "2":
            delete_all_expenses()

        elif choice == "3":
            delete_all()

        elif choice == "0":
            break

        else:
            print(f"{RED}Invalid choice.{RESET}\n")
