"""
Main entry point of the Smart Expense Tracker.
Starts the application and launches the menu system.
"""

from menu import menu
from config import LIGHT_BLUE, RESET


def main():
    print(f"{LIGHT_BLUE}==================================={RESET}")
    print("     SMART EXPENSE TRACKER")
    print(f"{LIGHT_BLUE}==================================={RESET}")

    menu()


if __name__ == "__main__":
    main()
