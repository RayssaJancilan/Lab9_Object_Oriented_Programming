books = []

def add_books():
    try:
        number = int(input("\nHow many books do you want to add? "))

        if number <= 0:
            print("Please enter a number greater than zero.")
            return

        for i in range(number):
            print(f"\nEnter details for Book {i + 1}")

            title = input("Book Title: ").strip()
            if not title:
                print("Book title cannot be empty.")
                continue

            if any(book["title"].lower() == title.lower()
                   for book in books):
                print("This book already exists!")
                continue

            author = input("Author: ").strip()
            if not author:
                print("Author cannot be empty.")
                continue

            while True:
                status = input(
                    "Availability (available/borrowed): "
                ).strip().lower()

                if status in ["available", "borrowed"]:
                    break
                else:
                    print("Invalid status. Please try again.")

            books.append({
                "title": title,
                "author": author,
                "status": status
            })

            print("Book successfully added!")

    except ValueError:
        print("Invalid input. Please enter a valid number.")


def display_books():
    print("\n========== LIBRARY BOOK LIST ==========")

    if not books:
        print("No books available in the library.")
        return

    for i, book in enumerate(books, start=1):
        print(f"\nBook {i}")
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Status:", book["status"].capitalize())

    print("\n=======================================")


def borrow_book():
    if not books:
        print("\nThere are no books in the library.")
        return

    title = input("\nEnter the title of the book to borrow: ").strip()

    for book in books:
        if book["title"].lower() == title.lower():

            if book["status"] == "available":
                book["status"] = "borrowed"
                print(f"\nSuccessfully borrowed '{book['title']}'!")
            else:
                print("\nSorry, this book is already borrowed.")

            return

    print("\nBook not found in the library.")


def return_book():
    if not books:
        print("\nThere are no books in the library.")
        return

    title = input("\nEnter the title of the book to return: ").strip()

    for book in books:
        if book["title"].lower() == title.lower():

            if book["status"] == "borrowed":
                book["status"] = "available"
                print(f"\nSuccessfully returned '{book['title']}'!")
            else:
                print("\nThis book is not currently borrowed.")

            return

    print("\nBook not found in the library.")


while True:
    print("\n====== LIBRARY BOOK MANAGEMENT SYSTEM ======")
    print("1. Add Books")
    print("2. Display All Books")
    print("3. Borrow a Book")
    print("4. Return a Book")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ").strip()

    if choice == "1":
        add_books()

    elif choice == "2":
        display_books()

    elif choice == "3":
        borrow_book()

    elif choice == "4":
        return_book()

    elif choice == "5":
        print("\nThank you for using the Library Book Management System!")
        break

    else:
        print("\nInvalid choice. Please select from 1 to 5.")
