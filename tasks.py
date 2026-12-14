class TaskNotFoundError(Exception):pass

def find_task(tasks,task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    raise TaskNotFoundError(f"No task with id {task_id}")

def add_task(tasks,title):
    task = {"id":len(tasks)+1,
             "title": title,
             "done":False}
    tasks.append(task)
    return task       

def list_tasks(tasks):
    return tasks

def complete_task(tasks, task_id):
   task= find_task(tasks,task_id)     
   task["done"]= True
   return task

def delete_task(tasks,task_id):
    task= find_task(tasks,task_id)
    tasks.remove(task)
    return task 

