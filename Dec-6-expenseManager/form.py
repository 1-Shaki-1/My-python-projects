import csv
from pathlib import Path

FILENAME = Path(__file__).resolve().parent / "data" / "sample.csv"

#name = input("Enter your name: ")
#age = input("Enter your age: ")
#print(f"Hello, {name}! You are {age} years old.")

def read_as_lists():
    with open(FILENAME, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

if __name__ == "__main__":
    print("\n--- Read as lists ---")
    read_as_lists()