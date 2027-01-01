import csv
from pathlib import Path

FILENAME = Path(__file__).resolve().parent / "data" / "sample.csv"
NEWFILENAME = Path(__file__).resolve().parent / "data" / "sample-copy.csv"

#name = input("Enter your name: ")
#age = input("Enter your age: ")
#print(f"Hello, {name}! You are {age} years old.")

def read_as_lists():
    with open(FILENAME, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)



#TODO: test this function, see how it goes
def write_as_lists():
    with open(FILENAME, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file)
            with open(NEWFILENAME,"w") as newfile:
                writer = csv.writer(newfile, delimiter=',')

                for line in reader:
                    writer.writerow(line)
                    print(line)

#Dictreader implementation
def read_as_listsDict():
    with open(FILENAME,"r") as newfile:
        reader = csv.DictReader(newfile)
        reader.fieldnames = [field.strip() for field in reader.fieldnames] # Strips whitespace from field names
        for line in reader:
            print(line['Age'])


print("\n--- Read as lists ---")
read_as_lists()
print("\n--- Write as lists ---")
write_as_lists()
print("\n--- Read as listsDict ---")
read_as_listsDict()
