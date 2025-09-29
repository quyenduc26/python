class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.borrowed_books = []

    def __str__(self):
        return f"| Name: {self.name}, Email: {self.email}, Borrowed Books: {[book.title for book in self.borrowed_books]}"