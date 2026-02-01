from book import Book
from member import Member
from librarian import Librarian
from file_manager import FileManager
from datetime import datetime

class Library:
    def __init__(self):
        self.__books = {}
        self.__members = {}
        self.__librarians = {}
        self.__transactions = []
        self.__file_manager = FileManager()
        self.load_data()
    
    def load_data(self):
        data = self.__file_manager.load_data()
        self.__books = {book['book_id']: Book(**book) for book in data.get('books', [])}
        self.__members = {member['person_id']: Member(member['person_id'], member['name']) 
                         for member in data.get('members', [])}
        self.__librarians = {librarian['person_id']: Librarian(librarian['person_id'], 
                             librarian['name'], librarian.get('employee_id', ''))
                             for librarian in data.get('librarians', [])}
        self.__transactions = data.get('transactions', [])
    
    def save_data(self):
        data = {
            'books': [{
                'book_id': book.book_id,
                'title': book.title,
                'author': book.author,
                'isbn': book.isbn,
                'is_available': book.is_available,
                'borrower_id': book.borrower_id
            } for book in self.__books.values()],
            'members': [{
                'person_id': member.person_id,
                'name': member.name
            } for member in self.__members.values()],
            'librarians': [{
                'person_id': librarian.person_id,
                'name': librarian.name,
                'employee_id': librarian.employee_id
            } for librarian in self.__librarians.values()],
            'transactions': self.__transactions
        }
        self.__file_manager.save_data(data)
    
    # Book Management
    def add_book(self, book_id, title, author, isbn=""):
        if book_id in self.__books:
            return False, "Book ID already exists!"
        self.__books[book_id] = Book(book_id, title, author, isbn)
        self.save_data()
        return True, "Book added successfully!"
    
    def get_all_books(self):
        return list(self.__books.values())
    
    def get_book(self, book_id):
        return self.__books.get(book_id)
    
    # Member Management
    def add_member(self, member_id, name):
        if member_id in self.__members:
            return False, "Member ID already exists!"
        self.__members[member_id] = Member(member_id, name)
        self.save_data()
        return True, "Member added successfully!"
    
    def get_all_members(self):
        return list(self.__members.values())
    
    def get_member(self, member_id):
        return self.__members.get(member_id)
    
    # Librarian Management
    def add_librarian(self, librarian_id, name, employee_id):
        if librarian_id in self.__librarians:
            return False, "Librarian ID already exists!"
        self.__librarians[librarian_id] = Librarian(librarian_id, name, employee_id)
        self.save_data()
        return True, "Librarian added successfully!"
    
    # Book Operations
    def borrow_book(self, book_id, member_id):
        book = self.__books.get(book_id)
        member = self.__members.get(member_id)
        
        if not book:
            return False, "Book not found!"
        if not member:
            return False, "Member not found!"
        if not book.is_available:
            return False, "Book is already borrowed!"
        
        if book.borrow(member_id):
            member.borrow_book(book_id)
            transaction = {
                'type': 'borrow',
                'book_id': book_id,
                'member_id': member_id,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.__transactions.append(transaction)
            self.save_data()
            return True, f"Book '{book.title}' borrowed successfully!"
        return False, "Failed to borrow book!"
    
    def return_book(self, book_id, member_id):
        book = self.__books.get(book_id)
        member = self.__members.get(member_id)
        
        if not book:
            return False, "Book not found!"
        if not member:
            return False, "Member not found!"
        if book.is_available:
            return False, "This book was not borrowed!"
        if book.borrower_id != member_id:
            return False, "This book was not borrowed by this member!"
        
        book.return_book()
        member.return_book(book_id)
        transaction = {
            'type': 'return',
            'book_id': book_id,
            'member_id': member_id,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.__transactions.append(transaction)
        self.save_data()
        return True, f"Book '{book.title}' returned successfully!"
    
    def search_books(self, keyword):
        results = []
        keyword = keyword.lower()
        for book in self.__books.values():
            if (keyword in book.title.lower() or 
                keyword in book.author.lower() or 
                keyword in book.isbn.lower()):
                results.append(book)
        return results