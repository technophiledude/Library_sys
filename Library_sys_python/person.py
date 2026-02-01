from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, person_id, name):
        self.__person_id = person_id
        self.__name = name
    
    @property
    def person_id(self):
        return self.__person_id
    
    @property
    def name(self):
        return self.__name
    
    @abstractmethod
    def get_role(self):
        pass
    
    def get_details(self):
        return f"ID: {self.__person_id}, Name: {self.__name}, Role: {self.get_role()}"