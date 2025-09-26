"""Module providing a function printing python version."""
import re
from datetime import datetime  

class Person:
    '''A class to represent a person with name, age, and birth date.'''
    def __init__(self, name,  date_of_birth):
        self.name = name
        self.age = 0
        self. date_of_birth =  date_of_birth
        
    def calculate_age(self, date_of_birth: str) -> int:
        # validate format bằng regex
        if not re.match(r"^\d{2}/\d{2}/\d{4}$", date_of_birth):
            raise ValueError("date_of_birth must be in format dd/mm/yyyy")

        year = int(date_of_birth.split("/")[2])
        current_year = datetime.now().year
        self.age = current_year - year
        return current_year - year
    
    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Date of Birth: {self.date_of_birth}"
    
def main():
    person = Person("Alice", "15/08/1990")
    person.calculate_age(person.date_of_birth)
    print(person) # Name: Alice, Age: 35, Date of Birth: 15/08/1990
    
if __name__ == "__main__":
    main()