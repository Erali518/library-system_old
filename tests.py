from datetime import date
from models import Book

assert Book("Abai zholy", "M. Auezov", 1942).is_old() is True
assert Book("New", "Author", date.today().year - 20).is_old() is False
print("Тесттер өтті")
