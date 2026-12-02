from utils.logger import log
tasks=[]
def addtask(title):
    if title == "":
        print("Title cannot be empty")
        return
    task = {
        "title":title,
        "completed":False
    }
    tasks.append(task)
    log("Task add successfully")

def viewtasks():
    if not tasks:
        print("No task is available")
        return
    number=1
    for task in tasks:
        if task["completed"]:
            status= "completed"
        else:
            status= "pending"
        print(f"{number}.{task["title"]} : {status}")
        number = number + 1

def marktask(tasknumber):
    if not tasks:
        print("No task available")
        return
    if tasknumber < 1 or tasknumber > len(tasks):
        print("Invalid tasknumber")
        return
    index = tasknumber - 1
    task = tasks[index]
    task["completed"] = True
    log("Task mark successfully")

def deletetask(tasknumber):
    if not tasks:
        print("No task available")
        return
    if tasknumber < 1 or tasknumber > len(tasks):
        print("Invalid tasknumber")
        return
    index = tasknumber - 1
    tasks.pop(index)
    log("Task delete successfully")


