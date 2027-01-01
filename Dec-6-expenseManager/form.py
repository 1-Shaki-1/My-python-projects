import csv
from pathlib import Path

FILENAME = Path(__file__).resolve().parent / "data" / "sample.csv"
NEWFILENAME

#name = input("Enter your name: ")
#age = input("Enter your age: ")
#print(f"Hello, {name}! You are {age} years old.")

def read_as_lists():
    with open(FILENAME, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

'''

#TODO: test this function, see how it goes
def write_as_lists():
    with open(NEWFILENAME,"w") as newfile
    writer = csv.writer(file, delimiter='/t')

    for line in reader:
        print(line)

#Dictreader implementation
def read_as_listsDict():
    with open(FILENAME,"r") as newfile
    Reader = csv.DictReader(file)

    for line in writer:
        print(line['_Age_')

'''
print("\n--- Read as lists ---")
read_as_lists()
