'''
PFS-VSP-007 & PFS-VSP-006
Weekend Exam: File Handling, Exceptions & Functions
1. Sales File: Validate Records and Calculate Revenue
Write sales_summary(filename). Read a shop's sales records and return (total_revenue, valid_records, invalid_records).

def sales_summary(filename):
    total_revenue = 0
    valid = 0
    invalid = 0
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                if len(parts) != 3:
                    invalid += 1
                    continue
                product = parts[0].strip()
                if product == "":
                    invalid += 1
                    continue
                try:
                    qty = int(parts[1].strip())
                    price = int(parts[2].strip())
                except ValueError:
                    invalid += 1
                    continue
                if qty <= 0 or price < 0:
                    invalid += 1
                    continue
                total_revenue += qty * price
                valid += 1
    except FileNotFoundError:
        return "Sales file not found"
    return (total_revenue, valid, invalid)
fname = input("Enter file name: ")
result = sales_summary(fname)
print(result)

2. Student Results: Generate a Clean Report
Write make_results(source, destination, pass_mark=35). Read student marks, write a result file, and return (processed,
invalid)

def make_results(source, destination, pass_mark=35):
    processed = 0
    invalid = 0
    output_lines = []
    try:
        with open(source, "r", encoding="utf-8") as src:
            for line in src:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                if len(parts) != 2:
                    invalid += 1
                    continue
                name = parts[0].strip()
                if name == "":
                    invalid += 1
                    continue
                try:
                    marks = int(parts[1].strip())
                except ValueError:
                    invalid += 1
                    continue
                if marks < 0 or marks > 100:
                    invalid += 1
                    continue
                status = "PASS" if marks >= pass_mark else "FAIL"
                output_lines.append(f"{name}|{marks}|{status}\n")
                processed += 1
    except FileNotFoundError:
        return "Student file not found"
    with open(destination, "w", encoding="utf-8") as dest:
        dest.writelines(output_lines)
    return (processed, invalid)
source = input("Enter source file name : ").strip()
destination = input("Enter destination file name : ").strip()
print(make_results(source, destination))

3. Attendance: Append Once per Student
Write mark_attendance(filename, student_id, name). Add a student to a text register without creating duplicate IDs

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

4. Inventory: Sell Stock Without Losing Other Records
Write sell_stock(filename, product_id, quantity_text). Update one product's stock in the same file and return the new stock
quantity.

def sell_stock(filename, product_id, quantity_text):
    try:
        quantity = int(quantity_text)
    except ValueError:
        return "Invalid quantity"
    if quantity <= 0:
        return "Quantity must be positive"
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        return "Inventory file not found"
    updated_lines = []
    found = False
    new_stock = 0
    for line in lines:
        item_id, stock_str = line.strip().split(",")
        if item_id == product_id:
            found = True
            current_stock = int(stock_str)
            if quantity > current_stock:
                return "Insufficient stock"
            new_stock = current_stock - quantity
            updated_lines.append(f"{item_id},{new_stock}\n")
        else:
            updated_lines.append(line)
    if not found:
        return "Product not found"
    with open(filename, "w", encoding="utf-8") as file:
        file.writelines(updated_lines)
    return new_stock
filename = input("Enter filename: ").strip()
product_id = input("Enter product ID: ").strip()
quantity_text = input("Enter quantity: ").strip()
print(sell_stock(filename, product_id, quantity_text))

5. Booking Cancellation: Delete Only the Matching Record
Write cancel_booking(filename, booking_id). Remove a cancelled booking from a text file while keeping the other
bookings.

def cancel_booking(filename, booking_id):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        return "Booking file not found"
    remaining_lines = []
    found = False
    for line in lines:
        current_id = line.strip().split(",")[0]
        if current_id == booking_id:
            found = True
        else:
            remaining_lines.append(line)
    if not found:
        return "Booking not found"
    with open(filename, "w", encoding="utf-8") as file:
        file.writelines(remaining_lines)
    return "Booking cancelled"
filename = input("Enter filename: ").strip()
booking_id = input("Enter booking ID: ").strip()
print(cancel_booking(filename, booking_id))

6. Merge Two Registration Files Without Duplicate Usernames
Write merge_users(first, second, destination). Combine two username files and return (unique_users, duplicate_entries).

def merge_users(first, second, destination):
    seen = set()
    unique_list = []
    duplicate_entries = 0
    try:
        for filename in (first, second):
            with open(filename, "r", encoding="utf-8") as file:
                for line in file:
                    username = line.strip().lower()
                    if username == "":
                        continue
                    if username in seen:
                        duplicate_entries += 1
                    else:
                        seen.add(username)
                        unique_list.append(username + "\n")
    except FileNotFoundError:
        return "Input file not found"
    with open(destination, "w", encoding="utf-8") as dest:
        dest.writelines(unique_list)
    return (len(unique_list), duplicate_entries)
first = input("Enter first filename: ").strip()
second = input("Enter second filename: ").strip()
destination = input("Enter destination filename: ").strip()
print(merge_users(first, second, destination))
'''










