import json
import os

class FileManager:
    def __init__(self, filename="library_data.json"):
        self.__filename = filename
    
    def load_data(self):
        if not os.path.exists(self.__filename):
            return {
                'books': [],
                'members': [],
                'librarians': [],
                'transactions': []
            }
        
        try:
            with open(self.__filename, 'r') as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return {
                'books': [],
                'members': [],
                'librarians': [],
                'transactions': []
            }
    
    def save_data(self, data):
        try:
            with open(self.__filename, 'w') as file:
                json.dump(data, file, indent=4)
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False