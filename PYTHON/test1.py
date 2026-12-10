'''
#PFS-VSP-007 & PFS-VSP-006
#Weekend Exam: Functions, Exception Handling & File Handling
#1. Shopping Bill with an Optional Discount
#Write calculate_bill(prices, discount_percent=0). Return a tuple (subtotal, discount, final_bill) for a customer cart.
def calculate_bill(prices, discount_percent=0):
    subtotal = 0
    for price in prices:
        subtotal += price
    discount = subtotal * discount_percent / 100
    final_bill = subtotal - discount
    return (subtotal, discount, final_bill)
prices = list(map(int, input("Enter prices: ").split()))
discount = int(input("Enter discount percentage: "))
if any(price < 0 for price in prices):
    print("Prices cannot be negative")
elif discount < 0 or discount > 100:
    print("Discount must be between 0 and 100")
else:
    print(calculate_bill(prices, discount))

2. Student Result: Average Is Not Enough
Write evaluate_marks(marks, pass_mark=35). Return (average, result), where average is rounded to two decimal
places.

def evaluate_marks(marks, pass_mark=35):
    if len(marks) == 0:
        return (0.0, "NO DATA")
    total = 0
    result = "PASS"
    for mark in marks:
        total += mark
        if mark < pass_mark:
            result = "FAIL"
    average = round(total / len(marks), 2)
    return (average, result)
marks = list(map(int, input("Enter subject marks: ").split()))
pass_mark = int(input("Enter pass mark: "))
if any(mark < 0 or mark > 100 for mark in marks):
    print("Marks must be between 0 and 100")
elif pass_mark < 0 or pass_mark > 100:
    print("Pass mark must be between 0 and 100")
else:
    print(evaluate_marks(marks, pass_mark))

3. Split a Restaurant Bill Safely
Write split_bill(total_text, people_text). Both arguments are strings. Return each person's share rounded to two decimal
places, or the specified error message.

def split_bill(total_text, people_text):
    try:
        total = float(total_text)
        people = int(people_text)
    except ValueError:
        return "Invalid numeric input"
    if total < 0 or people < 0:
        return "Values cannot be negative"
    try:
        share = total / people
        return round(share, 2)
    except ZeroDivisionError:
        return "People count cannot be zero"
total_text = input("Enter total bill: ")
people_text = input("Enter number of people: ")
print(split_bill(total_text, people_text))

4. ATM Withdrawal: Protect the Balance
Write withdraw(balance, amount_text). balance is a non-negative integer. Return the new integer balance on success or
an error message on failure.

def withdraw(balance, amount_text):
    try:
        amount = int(amount_text)
    except ValueError:
        return "Invalid amount"
    if amount <= 0:
        return "Amount must be positive"
    elif amount > balance:
        return "Insufficient balance"
    else:
        balance = balance - amount
        return balance
balance = int(input("Enter account balance: "))
amount_text = input("Enter withdrawal amount: ")
print(withdraw(balance, amount_text))

5. Order Quantities: One Bad Entry Must Not Stop Processing
Write summarize_quantities(entries). Return (total_quantity, valid_entries, invalid_entries). Each entry is a string
entered by a customer

def summarize_quantities(entries):
    total_quantity = 0
    valid_entries = 0
    invalid_entries = 0
    for entry in entries:
        try:
            quantity = int(entry)
            if quantity > 0:
                total_quantity += quantity
                valid_entries += 1
            else:
                invalid_entries += 1
        except ValueError:
            invalid_entries += 1
    return (total_quantity, valid_entries, invalid_entries)
entries = input("Enter order quantities: ").split()
print(summarize_quantities(entries))

6. Read a Daily Sales File with Damaged Entries
Write summarize_sales(filename). Read sales amounts from a text file and return (total_sales, valid_entries,
invalid_entries).

def summarize_sales(filename):
    total_sales = 0
    valid_entries = 0
    invalid_entries = 0
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                try:
                    amount = int(line)
                    if amount > 0:
                        total_sales += amount
                        valid_entries += 1
                    else:
                        invalid_entries += 1
                except ValueError:
                    invalid_entries += 1
    except FileNotFoundError:
        return "Sales file not found"
    return (total_sales, valid_entries, invalid_entries)
filename = input("Enter sales filename: ")
print(summarize_sales(filename))

7. Attendance Register: Append Without Duplicates
Write mark_attendance(filename, student_id, name). Record a student once in a text file using the format
student_id,name.

def mark_attendance(filename, student_id, name):
    try:
        with open(filename, "r") as file:
            for line in file:
                existing_id = line.strip().split(",")[0]
                if existing_id == student_id:
                    return "Already marked"
    except FileNotFoundError:
        pass
    with open(filename, "a") as file:
        file.write(student_id + "," + name + "\n")
    return "Attendance marked"
filename = input("Enter filename: ")
student_id = input("Enter student ID: ")
name = input("Enter student name: ")
print(mark_attendance(filename, student_id, name))

8. Find a Student Result in a File
Write find_result(filename, student_id). Search a text file whose records use the format ID|Name|Marks.


def find_result(filename, student_id):
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                data = line.split("|")
                sid = data[0]
                name = data[1]
                marks = int(data[2])
                if sid == student_id:
                    if marks >= 35:
                        result = "PASS"
                    else:
                        result = "FAIL"
                    return f"{name}: {marks} - {result}"
            return "Student not found"
    except FileNotFoundError:
        return "Student file not found"
filename = input("Enter filename: ")
student_id = input("Enter student ID: ")
print(find_result(filename, student_id))

9. Clean a Support Log into a New File
Write clean_log(source, destination). Copy useful log lines to a cleaned file and return the number of copied lines.


def clean_log(source, destination):
    try:
        with open(source, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        return "Source file not found"
    count = 0
    with open(destination, "w") as file:
        for line in lines:
            line = line.strip()
            if line == "":
                continue
            if line.startswith("#"):
                continue
            file.write(line + "\n")
            count += 1
    return count
source = input("Enter source filename: ")
destination = input("Enter destination filename: ")
print(clean_log(source, destination))

10. Expense Report: Read, Validate and Save
Write create_expense_report(source, destination). Read expense records, calculate category totals, and save a
summary report.

def create_expense_report(source, destination):
    food = 0
    travel = 0
    other = 0
    invalid = 0
    try:
        with open(source, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                data = line.split(",")
                if len(data) != 2:
                    invalid += 1
                    continue
                category = data[0].strip()
                amount_text = data[1].strip()
                try:
                    amount = int(amount_text)
                except ValueError:
                    invalid += 1
                    continue
                if category not in ["Food", "Travel", "Other"]:
                    invalid += 1
                    continue
                if amount <= 0:
                    invalid += 1
                    continue
                if category == "Food":
                    food += amount
                elif category == "Travel":
                    travel += amount
                elif category == "Other":
                    other += amount
    except FileNotFoundError:
        return "Expense file not found"
    total = food + travel + other
    with open(destination, "w") as file:
        file.write(f"Food: {food}\n")
        file.write(f"Travel: {travel}\n")
        file.write(f"Other: {other}\n")
        file.write(f"Total: {total}\n")
        file.write(f"Invalid: {invalid}\n")
    return "Report saved"
source = input("Enter expense filename: ")
destination = input("Enter report filename: ")
print(create_expense_report(source, destination))
'''





























