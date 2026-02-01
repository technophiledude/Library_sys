class Book:
    def __init__(self, book_id, title, author, isbn="", is_available=True, borrower_id=None):
        self.__book_id = book_id
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__is_available = is_available
        self.__borrower_id = borrower_id
    
    @property
    def book_id(self):
        return self.__book_id
    
    @property
    def title(self):
        return self.__title
    
    @property
    def author(self):
        return self.__author
    
    @property
    def isbn(self):
        return self.__isbn
    
    @property
    def is_available(self):
        return self.__is_available
    
    @property
    def borrower_id(self):
        return self.__borrower_id
    
    def borrow(self, member_id):
        if self.__is_available:
            self.__is_available = False
            self.__borrower_id = member_id
            return True
        return False
    
    def return_book(self):
        self.__is_available = True
        self.__borrower_id = None
    
    def get_details(self):
        status = "Available" if self.__is_available else f"Borrowed by: {self.__borrower_id}"
        return f"ID: {self.__book_id}, Title: {self.__title}, Author: {self.__author}, Status: {status}"