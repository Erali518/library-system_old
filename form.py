import tkinter as tk
from tkinter import messagebox
from models import Book

books = []


def show(items):
    box.delete(0, tk.END)
    for book in items:
        box.insert(tk.END, str(book))


def add():
    if not title.get().strip() or not author.get().strip() or not year.get().isdigit():
        messagebox.showwarning("Қате", "Барлық өрісті дұрыс толтырыңыз")
        return
    books.append(Book(title.get().strip(), author.get().strip(), int(year.get())))
    show(books)


def delete():
    if box.curselection():
        text = box.get(box.curselection()[0])
        books.remove(next(b for b in books if str(b) == text))
        show(books)


root = tk.Tk()
root.title("Кітапхана жүйесі")
fields = []
for row, name in enumerate(["Атауы", "Авторы", "Жылы"]):
    tk.Label(root, text=name).grid(row=row, column=0, padx=5, pady=3)
    entry = tk.Entry(root, width=30)
    entry.grid(row=row, column=1, padx=5)
    fields.append(entry)
title, author, year = fields

tk.Button(root, text="Кітап қосу", command=add).grid(row=3, column=0)
tk.Button(root, text="Жою", command=delete).grid(row=3, column=1)
tk.Button(root, text="Ескі кітаптар", command=lambda: show([b for b in books if b.is_old()])).grid(row=4, column=0)
tk.Button(root, text="Барлық кітап", command=lambda: show(books)).grid(row=4, column=1)
box = tk.Listbox(root, width=50)
box.grid(row=5, column=0, columnspan=2, padx=5, pady=5)
root.mainloop()
