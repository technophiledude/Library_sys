from library import Library

class Menu:
    def __init__(self):
        self.__library = Library()
        self.__current_user = None
    
    def display_menu(self):
        while True:
            print("\n" + "="*50)
            print("LIBRARY MANAGEMENT SYSTEM")
            print("="*50)
            print("1. Book Management")
            print("2. Member Management")
            print("3. Borrow/Return Operations")
            print("4. Search Books")
            print("5. View Reports")
            print("6. Exit")
            
            choice = input("\nSelect an option: ").strip()
            
            if choice == "1":
                self.__book_management_menu()
            elif choice == "2":
                self.__member_management_menu()
            elif choice == "3":
                self.__operations_menu()
            elif choice == "4":
                self.__search_books()
            elif choice == "5":
                self.__reports_menu()
            elif choice == "6":
                print("\nThank you for using Library Management System!")
                break
            else:
                print("Invalid option. Please try again.")
    
    def __book_management_menu(self):
        while True:
            print("\n" + "-"*40)
            print("BOOK MANAGEMENT")
            print("-"*40)
            print("1. Add New Book")
            print("2. View All Books")
            print("3. View Available Books")
            print("4. View Borrowed Books")
            print("5. Back to Main Menu")
            
            choice = input("\nSelect an option: ").strip()
            
            if choice == "1":
                self.__add_book()
            elif choice == "2":
                self.__view_all_books()
            elif choice == "3":
                self.__view_available_books()
            elif choice == "4":
                self.__view_borrowed_books()
            elif choice == "5":
                break
            else:
                print("Invalid option. Please try again.")
    
    def __member_management_menu(self):
        while True:
            print("\n" + "-"*40)
            print("MEMBER MANAGEMENT")
            print("-"*40)
            print("1. Add New Member")
            print("2. View All Members")
            print("3. View Member Details")
            print("4. Back to Main Menu")
            
            choice = input("\nSelect an option: ").strip()
            
            if choice == "1":
                self.__add_member()
            elif choice == "2":
                self.__view_all_members()
            elif choice == "3":
                self.__view_member_details()
            elif choice == "4":
                break
            else:
                print("Invalid option. Please try again.")
    
    def __operations_menu(self):
        while True:
            print("\n" + "-"*40)
            print("BORROW/RETURN OPERATIONS")
            print("-"*40)
            print("1. Borrow Book")
            print("2. Return Book")
            print("3. Back to Main Menu")
            
            choice = input("\nSelect an option: ").strip()
            
            if choice == "1":
                self.__borrow_book()
            elif choice == "2":
                self.__return_book()
            elif choice == "3":
                break
            else:
                print("Invalid option. Please try again.")
    
    def __reports_menu(self):
        while True:
            print("\n" + "-"*40)
            print("REPORTS")
            print("-"*40)
            print("1. Library Statistics")
            print("2. Borrowing History")
            print("3. Back to Main Menu")
            
            choice = input("\nSelect an option: ").strip()
            
            if choice == "1":
                self.__show_statistics()
            elif choice == "2":
                self.__show_borrowing_history()
            elif choice == "3":
                break
            else:
                print("Invalid option. Please try again.")
    
    def __add_book(self):
        print("\n--- Add New Book ---")
        book_id = input("Enter Book ID: ").strip()
        title = input("Enter Title: ").strip()
        author = input("Enter Author: ").strip()
        isbn = input("Enter ISBN (optional): ").strip()
        
        success, message = self.__library.add_book(book_id, title, author, isbn)
        print(message)
    
    def __view_all_books(self):
        books = self.__library.get_all_books()
        if not books:
            print("\nNo books available in the library.")
            return
        
        print("\n" + "="*80)
        print(f"{'ID':<10} {'Title':<30} {'Author':<25} {'Status':<10}")
        print("="*80)
        for book in books:
            status = "Available" if book.is_available else "Borrowed"
            print(f"{book.book_id:<10} {book.title:<30} {book.author:<25} {status:<10}")
    
    def __view_available_books(self):
        books = self.__library.get_all_books()
        available_books = [book for book in books if book.is_available]
        
        if not available_books:
            print("\nNo available books at the moment.")
            return
        
        print("\n" + "="*80)
        print(f"{'ID':<10} {'Title':<30} {'Author':<25} {'ISBN':<15}")
        print("="*80)
        for book in available_books:
            print(f"{book.book_id:<10} {book.title:<30} {book.author:<25} {book.isbn:<15}")
    
    def __view_borrowed_books(self):
        books = self.__library.get_all_books()
        borrowed_books = [book for book in books if not book.is_available]
        
        if not borrowed_books:
            print("\nNo books are currently borrowed.")
            return
        
        print("\n" + "="*80)
        print(f"{'ID':<10} {'Title':<30} {'Author':<25} {'Borrower ID':<12}")
        print("="*80)
        for book in borrowed_books:
            print(f"{book.book_id:<10} {book.title:<30} {book.author:<25} {book.borrower_id:<12}")
    
    def __add_member(self):
        print("\n--- Add New Member ---")
        member_id = input("Enter Member ID: ").strip()
        name = input("Enter Member Name: ").strip()
        
        success, message = self.__library.add_member(member_id, name)
        print(message)
    
    def __view_all_members(self):
        members = self.__library.get_all_members()
        if not members:
            print("\nNo members registered.")
            return
        
        print("\n" + "="*60)
        print(f"{'ID':<10} {'Name':<30} {'Borrowed Books':<15}")
        print("="*60)
        for member in members:
            borrowed_count = len(member.get_borrowed_books())
            print(f"{member.person_id:<10} {member.name:<30} {borrowed_count:<15}")
    
    def __view_member_details(self):
        member_id = input("Enter Member ID: ").strip()
        member = self.__library.get_member(member_id)
        
        if not member:
            print("Member not found!")
            return
        
        print(f"\nMember Details:")
        print(f"ID: {member.person_id}")
        print(f"Name: {member.name}")
        
        borrowed_books = member.get_borrowed_books()
        if borrowed_books:
            print("\nBorrowed Books:")
            for book_id in borrowed_books:
                book = self.__library.get_book(book_id)
                if book:
                    print(f"  - {book.title} (ID: {book.book_id})")
        else:
            print("\nNo books currently borrowed.")
    
    def __borrow_book(self):
        print("\n--- Borrow Book ---")
        member_id = input("Enter Member ID: ").strip()
        book_id = input("Enter Book ID: ").strip()
        
        success, message = self.__library.borrow_book(book_id, member_id)
        print(message)
    
    def __return_book(self):
        print("\n--- Return Book ---")
        member_id = input("Enter Member ID: ").strip()
        book_id = input("Enter Book ID: ").strip()
        
        success, message = self.__library.return_book(book_id, member_id)
        print(message)
    
    def __search_books(self):
        keyword = input("Enter search keyword (title, author, or ISBN): ").strip()
        results = self.__library.search_books(keyword)
        
        if not results:
            print("No books found matching your search.")
            return
        
        print(f"\nFound {len(results)} book(s):")
        print("="*80)
        print(f"{'ID':<10} {'Title':<30} {'Author':<25} {'Status':<10}")
        print("="*80)
        for book in results:
            status = "Available" if book.is_available else "Borrowed"
            print(f"{book.book_id:<10} {book.title:<30} {book.author:<25} {status:<10}")
    
    def __show_statistics(self):
        books = self.__library.get_all_books()
        members = self.__library.get_all_members()
        
        total_books = len(books)
        available_books = len([b for b in books if b.is_available])
        borrowed_books = total_books - available_books
        total_members = len(members)
        
        print("\n" + "="*40)
        print("LIBRARY STATISTICS")
        print("="*40)
        print(f"Total Books: {total_books}")
        print(f"Available Books: {available_books}")
        print(f"Borrowed Books: {borrowed_books}")
        print(f"Total Members: {total_members}")
        print("="*40)
    
    def __show_borrowing_history(self):
        # This would show transaction history
        print("\nBorrowing history feature would be implemented here.")
        print("It would display all borrow/return transactions with dates.")