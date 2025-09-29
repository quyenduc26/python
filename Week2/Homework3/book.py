class Book:
    def __init__(self, title, author, year_published, available, genre):
        self.title = title
        self.author = author
        self.year_published = year_published
        self.available = available
        self.genre = genre

    def __str__(self):
        return f"| Title: '{self.title}' by {self.author} ({self.year_published}) - {self.genre}, Available: {self.available}"