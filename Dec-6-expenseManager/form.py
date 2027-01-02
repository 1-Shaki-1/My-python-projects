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
                writer = csv.writer(newfile,  delimiter="\t")

                for line in reader:
                    writer.writerow(line)
                    print(line)

#Dictreader implementation
def read_as_listsDict():
    with open(FILENAME,"r") as file:
        reader = csv.DictReader(file)
        reader.fieldnames = [field.strip() for field in reader.fieldnames] # Strips whitespace from field names
        for line in reader:
            print(line)

def write_as_listsDict():
    with open(FILENAME,"r") as file:
        reader = csv.DictReader(file)
        reader.fieldnames = [field.strip() for field in reader.fieldnames] # Strips whitespace from field names
        with open(NEWFILENAME,"w") as newfile:
            writer = csv.DictWriter(newfile, fieldnames=reader.fieldnames, delimiter="\t")
            writer.writeheader()
            for line in reader:
                writer.writerow(line)
                print(line)
                
def add_expense(date, purchase, amount, category):
    with open(FILENAME, "a", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Date", "Purchase", "Amount", "Category"]
        )

        writer.writerow({
            "Date": date,
            "Purchase": purchase,
            "Amount": amount,
            "Category": category
        })
        
def delete_expense(row_number):
    with open(FILENAME, "r", encoding="utf-8", newline="") as file:
        reader = list(csv.DictReader(file))
        if 0 <= row_number < len(reader):
            del reader[row_number]
        else:
            print("Invalid row number.")
            return

    with open(FILENAME, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Date", "Purchase", "Amount", "Category"]
        )
        writer.writeheader()
        writer.writerows(reader)
        
print("\n--- Read as lists ---")
read_as_lists()
print("\n--- Write as lists ---")
write_as_lists()
print("\n--- Read as listsDict ---")
read_as_listsDict()
print("\n--- Write as listsDict ---")
write_as_listsDict()