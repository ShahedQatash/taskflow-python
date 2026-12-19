from manager import TaskManager, TaskNotFoundError
from store import Storage



def main():
    print("Welcome back to TaskFlow")
    storage = Storage()
    manager = TaskManager()
    manager.tasks = storage.load()

    while True:
         print("1 Add · 2 List · 3 Complete · 4 Delete · 5 Quit")
         choice = input("> ")

         if choice == "1":
              print("enter title name")
              title = input()
              if title.strip()=="":
                print("please enter a name ")
              else:  
                manager.add(title)
                print(f"Added :{title}")


         elif choice =="2":
               for t in manager.list():
                   print(f"{t.id}. {t.title} - {t.done}")


         elif choice == "3":
            print ("enter task id")
            try:
                task_id = int (input())
                task= manager.complete(task_id)
                print(f"Completed: {task.title}")

            except TaskNotFoundError:
                print(f"no task with this id {task_id}")

            except ValueError:
                print("you should enter number ")

         elif choice == "4":
            print ("enter task id")
            try:
                task_id = int (input())
                task= manager.delete(task_id)
                print(f"Deleted: {task.title}")

            except TaskNotFoundError:
                print(f"no task with this id {task_id}")

            except ValueError:
                print("you should enter number ")

         elif choice == "5":
            storage.save(manager.tasks)
            break
         else:
             print("Wrong choice ")

              
if __name__ == "__main__":
    main() 