"""Module providing a function printing python version."""
class Person:
    '''A class to represent a person with name, age, and birth date.'''
    def __init__(self, name, age,  date_of_birth):
        self.name = name
        self.age = age
        self. date_of_birth =  date_of_birth
        
    def calculate_year_of_birth(self, current_year):
        '''Calculate the year of birth based on current year and age.'''
        return current_year - self.age
    
    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Date of Birth: {self.date_of_birth}"
    
