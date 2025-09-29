from user import User
from book import Book
from functools import partial


class LibraryManagementSystem:
    def __init__(self):
        self.books = {}
        self.users = {}

    def add_book(self, title, author, year_published, genre):
        book_id = len(self.books) + 1
        if book_id in self.books:
            print("Book ID already exists.")
            return
        self.books[book_id] = Book(title, author, year_published, "Yes", genre)

    def add_user(self, name, email):
        user_id = len(self.users) + 1
        self.users[user_id] = User( name, email)
    
    #search book by title or author
    def normalize(self, s):
        return s.strip().lower()

    def match_query(self, query, book):
        return self.normalize(query) in self.normalize(book.title) or self.normalize(query) in self.normalize(book.author)

    def search_books(self, query):
        return list(filter(partial(self.match_query, query), self.books.values()))
    #-----

    def borrow_book(self, user_id, book_id):
        if user_id not in self.users:
            print("User not found.")
            return
        if book_id not in self.books:
            print("Book not found.")
            return
        book = self.books[book_id]
        user = self.users[user_id]
        if not book.available:
            print("Book is already borrowed.")
            return
        book.available = False
        user.borrowed_books.append(book)

    def return_book(self, user_id, book_id):
        if user_id not in self.users:
            print("User not found.")
            return
        user = self.users[user_id]
        for book in user.borrowed_books:
            if book_id in self.books and self.books[book_id] == book:
                book.available = True
                user.borrowed_books.remove(book)
                return
        print("Book not borrowed by user.")

    def view_books(self):
        for id, book in self.books.items():
            print("ID:", id, book)

    def view_users(self):
        for id, user in self.users.items():
            print("ID:", id, user)
            
def main():
    lms = LibraryManagementSystem()
    lms.add_user("Alice", "alice@example.com")
    lms.add_user("Bob", "bob@example.com")
    
    lms.add_book("The Great Gatsby", "F. Scott Fitzgerald", 1925, "Fiction")
    lms.add_book("To Kill a Mockingbird", "Harper Lee", 1960, "Fiction")
    

    
    print("Welcome to the Library Management System!")  
    print("Options:")
    print("1. Add Book")
    print("2. Add User")
    print("3. Search Books")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. View Books")
    print("7. View Users")
    print("8. Exit")

    while True:
        choice = input("Enter your choice (1-8): ")
        if choice == '1':
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            year_published = int(input("Enter year published: "))
            genre = input("Enter book genre: ")
            lms.add_book(title, author, year_published, genre)
        elif choice == '2':
            name = input("Enter user name: ")
            email = input("Enter user email: ")
            lms.add_user(name, email)
        elif choice == '3':
            keyword = input("Enter search keyword: ")
            results = lms.search_books(keyword)
            for book in results:
                print(book)
        elif choice == '4':
            user_id = int(input("Enter user ID: "))
            book_id = int(input("Enter book ID: "))
            lms.borrow_book(user_id, book_id)
        elif choice == '5':
            user_id = int(input("Enter user ID: "))
            book_id = int(input("Enter book ID: "))
            lms.return_book(user_id, book_id)
        elif choice == '6':
            lms.view_books()
        elif choice == '7':
            lms.view_users()
        elif choice == '8':
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
            
if __name__ == "__main__":
    main()