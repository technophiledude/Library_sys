from person import Person

class Member(Person):
    def __init__(self, person_id, name):
        super().__init__(person_id, name)
        self.__borrowed_books = []
    
    def get_role(self):
        return "Member"
    
    def borrow_book(self, book_id):
        self.__borrowed_books.append(book_id)
    
    def return_book(self, book_id):
        if book_id in self.__borrowed_books:
            self.__borrowed_books.remove(book_id)
    
    def get_borrowed_books(self):
        return self.__borrowed_books.copy()
    
    def get_details(self):
        base_details = super().get_details()
        return f"{base_details}, Borrowed Books: {len(self.__borrowed_books)}"