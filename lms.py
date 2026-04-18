from datetime import datetime

# ------------------ DATA ------------------ #
library = {
    "101": {"name": "Python Basics", "available": True},
    "102": {"name": "Data Structures", "available": True},
    "103": {"name": "Machine Learning", "available": True}
}

issued_books = {}

# ------------------ UTIL FUNCTIONS ------------------ #
def get_valid_book():
    while True:
        book_id = input("Enter Book ID: ")
        if book_id in library:
            return book_id
        else:
            print(" Invalid Book ID! Please Try again.")

def get_valid_days():
    while True:
        try:
            days = int(input("Enter number of days: "))
            if days > 0:
                return days
            else:
                print("Enter a positive number!")
        except:
            print(" Invalid input! Enter a number.")

# ------------------ FEATURES ------------------ #
def display_books():
    print("\n BOOK LIST")
    print("-" * 40)
    for book_id, details in library.items():
        status = "Available" if details["available"] else "Issued"
        print(f"ID: {book_id} | {details['name']} | {status}")
    print("-" * 40)

def add_book():
    print("\n➕ ADD NEW BOOK")
    print("-" * 30)

    while True:
        book_id = input("Enter New Book ID: ")
        if book_id in library:
            print(" Book ID already exists!")
        else:
            break

    book_name = input("Enter Book Name: ")

    library[book_id] = {
        "name": book_name,
        "available": True
    }

    print(f"✅ Book '{book_name}' added successfully!")

def remove_book():
    book_id = input("Enter Book ID to remove: ")

    if book_id in library:
        del library[book_id]
        print("✅ Book removed successfully!")
    else:
        print(" Book not found!")

def search_book():
    name = input("Enter book name to search: ").lower()

    found = False
    for book_id, details in library.items():
        if name in details["name"].lower():
            print(f"ID: {book_id} | {details['name']}")
            found = True

    if not found:
        print(" No matching book found!")

def issue_book():
    display_books()
    book_id = get_valid_book()

    if library[book_id]["available"]:
        student = input("Enter Student Name: ")
        days = get_valid_days()
        issue_date = datetime.now()

        issued_books[book_id] = {
            "student": student,
            "issue_date": issue_date,
            "days": days
        }

        library[book_id]["available"] = False

        print(f"\n Book issued to {student}")
        print(f" Return within {days} days to avoid fine!")

    else:
        print(" Book already issued!")

def calculate_fine(extra_days):
    fine = 0
    for day in range(1, extra_days + 1):
        week = (day - 1) // 7 + 1
        rate = 10

        for i in range(1, week + 1):
            rate *= i

        fine += rate
    return fine

def return_book():
    book_id = input("Enter Book ID to return: ")

    if book_id in issued_books:
        record = issued_books[book_id]

        return_date = datetime.now()
        issue_date = record["issue_date"]
        allowed_days = record["days"]

        used_days = (return_date - issue_date).days

        print(f"\n Used Days: {used_days}")
        print(f" Allowed Days: {allowed_days}")

        if used_days > allowed_days:
            extra_days = used_days - allowed_days
            fine = calculate_fine(extra_days)

            print(f" Late Return! Extra Days: {extra_days}")
            print(f" Fine: ₹{fine}")
        else:
            print(" Book returned on time!")

        library[book_id]["available"] = True
        del issued_books[book_id]

    else:
        print(" Invalid Book ID or not issued!")

def show_notice():
    print("\n FINE RULES")
    print("-" * 40)
    print("1st Week  → ₹10/day")
    print("2nd Week → ₹20/day")
    print("3rd Week → ₹60/day")
    print("4th Week → ₹240/day")
    print("Pattern continues (multiplying)")
    print("-" * 40)

# ------------------ MAIN LOOP ------------------ #
def main():
    while True:
        print("\n====== 📚 LIBRARY MENU ======")
        print("1. Display Books")
        print("2. Add Book")
        print("3. Remove Book")
        print("4. Search Book")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Fine Rules")
        print("8. Exit")
        print("=============================")

        choice = input("Enter choice (1-8): ")

        if choice == "1":
            display_books()
        elif choice == "2":
            add_book()
        elif choice == "3":
            remove_book()
        elif choice == "4":
            search_book()
        elif choice == "5":
            issue_book()
        elif choice == "6":
            return_book()
        elif choice == "7":
            show_notice()
        elif choice == "8":
            print(" Exiting... Thank you!")
            break
        else:
            print(" Invalid choice! Try again.")

# ------------------ RUN ------------------ #
main()