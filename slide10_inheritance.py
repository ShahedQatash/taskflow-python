class Task:
    def __init__(self, title, owner):
        self.title= title
        self.owner= owner

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def can_delete(self,task):
        return task.owner == self.email

class Admin(User):
    def __init__(self, name, email, team):
        super().__init__(name, email)  
        self.team= team   

    def can_delete(self, task):
        return True

class Guest(User):
    def can_delete(self, task):
        return False


task = Task("Deploy","ali@gmail.com")
u = User("Sara","sara@gmail.com")   
a = Admin("Omer","omer@gmail.com","dev")
g = Guest("adam", "adam@gmail.com")

print(u.can_delete(task))
print(a.can_delete(task))
print(g.can_delete(task))
print(task.owner)