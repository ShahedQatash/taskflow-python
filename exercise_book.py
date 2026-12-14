from dataclasses import dataclass,asdict

@dataclass
class Book:
    title: str
    author: str
    available: bool =  True

    def borrow(self) -> None:
        self.available = False

t = Book("cleane code","Robert")
t.borrow()

data = asdict(t)
print(data)

t2 =  Book(**data)
print(t2)




