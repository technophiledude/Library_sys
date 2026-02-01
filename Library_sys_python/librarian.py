from person import Person

class Librarian(Person):
    def __init__(self, person_id, name, employee_id):
        super().__init__(person_id, name)
        self.__employee_id = employee_id
    
    def get_role(self):
        return "Librarian"
    
    @property
    def employee_id(self):
        return self.__employee_id
    
    def get_details(self):
        return f"{super().get_details()}, Employee ID: {self.__employee_id}"