import json
from pathlib import Path

DATA = Path("library.json")

class BookAlreadyBorrowedError(Exception): pass
class BookNotBorrowedError(Exception): pass


def save_books(books):
    with open(DATA, "w") as f:
        json.dump(books, f)

def load_books():
    if not DATA.exists():
        return []
    with open(DATA, "r") as f:
        return json.load(f)

def borrow_book(books, title):
    for t in books:
         if t["title"] ==title:
                if t["borrowed"] == False:
                        t["borrowed"]= True
                        return t
                raise BookAlreadyBorrowedError("the booke is borrowed")
    

def return_book(books, title):
    for t in books:
        if t["title"] == title:
                if t["borrowed"] == False:   
                    raise BookNotBorrowedError("the booke is not borrowed")
                t["borrowed"]= False    
                return t    
books = load_books()
if not books:
     books =[{"title": "book1", "borrowed": True},
             {"title": "book2", "borrowed": False},
             {"title": "book3", "borrowed": True}]

print(books)

