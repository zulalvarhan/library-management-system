from book_service import *
from member_service import *
from loan_service import *

while True:

    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")

    print("\nBOOK OPERATIONS")
    print("1. Add Book")
    print("2. List Books")
    print("3. Update Book")
    print("4. Delete Book")

    print("\nMEMBER OPERATIONS")
    print("5. Add Member")
    print("6. List Members")
    print("7. Update Member")
    print("8. Delete Member")

    print("\nLOAN OPERATIONS")
    print("9. Borrow Book")
    print("10. List Loans")
    print("11. Return Book")
    print("12. Delete Loan")

    print("\n13. Exit")

    choice = input("\nSelect: ")

    # ==========================
    # BOOK
    # ==========================

    if choice == "1":

        title = input("Title: ")
        author = input("Author: ")

        add_book(title, author)

        print("\n Book added successfully!")

    elif choice == "2":

        books = list_books()

        if not books:

            print("\nNo books found.")

        else:

            print("\n========== BOOK LIST ==========")

            for book in books:

                print(f"\nBook ID : {book[0]}")
                print(f"Title   : {book[1]}")
                print(f"Author  : {book[2]}")
                print(f"Status  : {book[3]}")
                print("---------------------------")

    elif choice == "3":

        book_id = input("Book ID: ")
        new_title = input("New Title: ")
        new_author = input("New Author: ")

        update_book(book_id, new_title, new_author)

        print("\n Book updated successfully!")

    elif choice == "4":

        book_id = input("Book ID: ")

        delete_book(book_id)

        print("\n Book deleted successfully!")

    # ==========================
    # MEMBER
    # ==========================

    elif choice == "5":

        name = input("Member Name: ")

        add_member(name)

        print("\n Member added successfully!")

    elif choice == "6":

        members = list_members()

        if not members:

            print("\nNo members found.")

        else:

            print("\n========== MEMBER LIST ==========")

            for member in members:

                print(f"\nMember ID : {member[0]}")
                print(f"Name      : {member[1]}")
                print("---------------------------")

    elif choice == "7":

        member_id = input("Member ID: ")
        new_name = input("New Name: ")

        update_member(member_id, new_name)

        print("\n Member updated successfully!")

    elif choice == "8":

        member_id = input("Member ID: ")

        delete_member(member_id)

        print("\n Member deleted successfully!")

    # ==========================
    # LOAN
    # ==========================

    elif choice == "9":

        member_id = input("Member ID: ")
        book_id = input("Book ID: ")

        borrow_book(book_id, member_id)

        print("\n Book borrowed successfully!")

    elif choice == "10":

        loans = list_loans()

        if not loans:

            print("\nNo loan records found.")

        else:

            print("\n========== LOAN LIST ==========")

            for loan in loans:

                print(f"\nLoan ID   : {loan[0]}")
                print(f"Book      : {loan[1]}")
                print(f"Member    : {loan[2]}")
                print(f"Loan Date : {loan[3]}")
                print(f"Status    : {loan[4]}")
                print("---------------------------")

    elif choice == "11":

        loan_id = input("Loan ID: ")

        return_book(loan_id)

        print("\n Book returned successfully!")

    elif choice == "12":

        loan_id = input("Loan ID: ")

        delete_loan(loan_id)

        print("\n Loan deleted successfully!")

    elif choice == "13":

        print("\n👋 Goodbye!")

        break

    else:

        print("\n❌ Invalid selection!")