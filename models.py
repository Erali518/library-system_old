class Book:
    def __init__(self, title, author, year):
        self._title = title
        self._author = author
        self._year = year

    def __str__(self):
        return f"{self._title} - {self._author} ({self._year})"
