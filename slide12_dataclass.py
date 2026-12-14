from dataclasses import dataclass, asdict

@dataclass
class Task:
    id: int 
    title: str
    done: bool = False

t = Task(1,"Deploy")

data = asdict(t)
print(data)

t2 = Task(**data)
print(t2)