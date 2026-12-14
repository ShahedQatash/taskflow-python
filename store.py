import json 
from pathlib import Path
from dataclasses import asdict
from models import Task

class Storage:
    def __init__(self):
        self.path = Path("tasks_oop.json")

    def save(self, tasks):   
        data = []
        for t in tasks:
            data.append(asdict(t))
        with open(self.path ,"w") as f:
            json.dump(data, f)    


    def load(self):
        if not self.path.exists():
            return[]
        try:
            with open(self.path, "r") as f :
                data = json.load(f)
            tasks =[]
            for d in data:
                tasks.append( Task (**d))    
            return tasks
        except json.JSONDecodeError:
            self.path.rename("tasks_oop.backup.json")    
            return[]

        


