"""Shared input and display helpers."""
from datetime import datetime


def pause():
    input("\nPress Enter to continue...")


def required_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_int(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum is not None and value < minimum:
                raise ValueError
            if maximum is not None and value > maximum:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a valid whole number.")


def read_score(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if 0 <= value <= 100:
                return value
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def read_date(prompt):
    while True:
        value = input(prompt).strip()
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Use date format YYYY-MM-DD (example: 2026-12-01).")


def print_table(rows, columns):
    if not rows:
        print("No records found.")
        return
    widths = [len(label) for label, _ in columns]
    values = []
    for row in rows:
        line = [str(row[key]) if row[key] is not None else "-" for _, key in columns]
        values.append(line)
        widths = [max(widths[i], len(line[i])) for i in range(len(columns))]
    header = " | ".join(label.ljust(widths[i]) for i, (label, _) in enumerate(columns))
    print(header)
    print("-+-".join("-" * width for width in widths))
    for line in values:
        print(" | ".join(line[i].ljust(widths[i]) for i in range(len(columns))))
