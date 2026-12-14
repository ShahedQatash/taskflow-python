PRIORITIES = ("low", "medium", "high")

class Task:
    def __init__(self, title, priority="medium"):
        self.title = title
        self.priority = priority

    @property
    def priority(self):
        return self._priority

    @priority.setter
    def priority(self, value):
        if value not in PRIORITIES:
            raise ValueError(f"Invalid priority: {value}")
        self._priority = value

t = Task("Deploy", "high")
print(t.priority)
t.priority = "urgent"