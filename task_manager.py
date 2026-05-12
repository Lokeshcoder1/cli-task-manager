import json
from datetime import datetime
import time
import logging
from logging import basicConfig

logging.basicConfig(level=logging.INFO)
def log_action(func):
    def wrapper(*args,**kwargs):

        logging.info(f"[LOG] calling...{func.__name__}")
        start = time.time()
        result=func(*args,**kwargs)
        end=time.time()
        logging.info(f"Finishing [LOG]{func.__name__} it takes {end-start:.4f} ")
        return result
    return wrapper



class Task:
    def __init__(self,title,description=''):
        self.title=title
        self.description=description
        self.done=False
        self.created_at=datetime.now()

    def mark_done(self):
        self.done=True

    def __str__(self):
        status = "✓" if self.done else "✗"
        return f"[{status}]{self.title} {self.description} {self.created_at.strftime('%y-%m-%d')}"

    def to_dict(self):
        return {
            'title':self.title,
            'description':self.description,
            'done':self.done,
            'created_at':self.created_at.isoformat()
        }
    @classmethod
    def from_dict(cls,data):
        task=cls(data['title'],data['description'])
        task.done=data['done']
        task.created_at=datetime.fromisoformat(data['created_at'])
        return task


class TaskManager:
    def __init__(self,tasks=None):
        self.tasks=tasks if tasks is not None else []

    @log_action
    def add_task(self,title,description=''):
        task=Task(title,description)
        self.tasks.append(task)
        return task

    @log_action
    def remove_task(self,index):
        if 0<=index<len(self.tasks):
            return self.tasks.pop(index)
        raise IndexError("Index number doesnt exist")

    @log_action
    def mark_done(self,index):
        self.tasks[index].mark_done()

    @log_action
    def list_tasks(self,show_done=True):
        if show_done:
            return [str(t) for t in self.tasks]
        else:
            return [str(t) for t in self.tasks if not t.done]

    @log_action
    def pending_count(self):
        return len([str(t) for t in self.tasks if not t.done])

    @log_action
    def len_tasks(self):
        return len(self.tasks)


class FileStorage:
    def __init__(self,filename='tasks.json'):
        self.filename=filename

    def save(self,task_manager):
        data=[task.to_dict() for task in task_manager.tasks]
        with open(self.filename,'w') as f:
            json.dump(data,f,indent=2)

    def load(self):
        try:
            with open (self.filename,'r') as f:
                data=json.load(f)
            return [Task.from_dict(item) for item in data]
        except FileNotFoundError:
            return []



if __name__ == "__main__":
    version='1.1.0'
    storage=FileStorage('tasks.json')
    loaded_tasks=storage.load()
    tm=TaskManager(loaded_tasks)

    def to_display(show_done=True):
        for i, task_str in enumerate(tm.list_tasks(show_done)):
            print(f"{i}. {task_str}")
        print()

    print("\n         Welcome To Task Manager\n")

    while True:
        print("1.To display all your Tasks\n2.To display only pending Tasks\n3.To add a Task\n4.To mark down the completed Tasks\n5.To remove task\n6.To exit\n7.To print version of the task manager")
        command=int(input("Enter the option no : "))
        if command <=0 or command>7:
            print("Enter valid options from the above ")
        else:
            if command==1:
                to_display()
            elif command==2:
                to_display(show_done=False)
            elif command==3:
                task=input("Enter Task here : ")
                desc=input("Enter Task Description or you can skip by enter : ")
                tm.add_task(task,desc)
                storage.save(tm)
            elif command==4:
                to_display()
                idx=int(input("Which task is done or not done"))
                if idx >=tm.len_tasks():
                    print("Task Index out of Range")
                else:
                    tm.mark_done(idx)
                    storage.save(tm)
            elif command==5:
                to_display()
                idx=int(input("Which task is do you want to remove"))
                if idx >=tm.len_tasks():
                    print("Task Index out of Range")
                else:
                    tm.remove_task(idx)
                    storage.save(tm)
            elif command==7:
                print(f"version : {version}")
            elif command==6:
                storage.save(tm)
                break





