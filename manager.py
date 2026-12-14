from models import Task
class TaskNotFoundError(Exception):pass

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add(self, title):
        new_id =1
        for t in self.tasks:
            
            if t.id >= new_id:
                new_id= t.id +1
        task = Task( new_id , title)
        self.tasks.append(task)
        return task

    def list(self):
        return self.tasks

    def find(self,task_id):
        for t in self.tasks:
            if t.id == task_id:
                return t
        raise TaskNotFoundError(f"No task with id {task_id}")

    def complete(self, task_id):
        task = self.find(task_id)     
        task.mark_done()
        return task

    def delete(self,task_id):
        task= self.find(task_id)
        self.tasks.remove(task)
        return task 

