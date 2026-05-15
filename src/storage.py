"""
Handles data storage for the Smart Expense Tracker.
Loads and saves expenses and salary data using a JSON file.
"""

import json
import os
from config import FILE_NAME

expenses = []
salary_1 = 0
salary_2 = 0


def load_data():
    global expenses, salary_1, salary_2

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

            expenses = data.get("expenses", [])
            salary_1 = data.get("salary_1", 0)
            salary_2 = data.get("salary_2", 0)


def save_data():
    data = {
        "expenses": expenses,
        "salary_1": salary_1,
        "salary_2": salary_2,
    }

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)
