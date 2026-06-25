import os
from asyncio import tasks
from datetime import datetime

import json


class Task:

    next_id = 0

    def __init__(self, description = None, id = None,  status = None, updated_at = None ):
        if id is None:
            self.id = Task.next_id + 1
        else:
            self.id = id
        Task.next_id += 1
        self._description = description
        if status is None:
            self.status = "ToDo"
        else:
            self.status = status
        self.created_at = str(datetime.now())
        if updated_at is None:
            self.updated_at = str(datetime.now())
        else:
            self.updated_at = str(updated_at)

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value
        self.status = "ToDo"
        self.updated_at = str(datetime.now())

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value
        self.updated_at = str(datetime.now())

    def __str__(self):
        return str(f"ID: {self.id}, Description: {self.description}, "
                   f"Status: {self.status}, Updated: {self.updated_at}")

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status,
            "updated_at": self.updated_at
        }

    @staticmethod
    def from_dict(data):
        return Task(
            data["description"],
            data["id"],
            data["status"],
            data["updated_at"]
        )

tasks = []

if not os.path.exists("data.json"):
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump([], file)
else:
    with open("data.json", "r", encoding="utf-8") as file:
        tasks_date = json.load(file)

    for task_date in tasks_date:
        task = Task.from_dict(task_date)
        tasks.append(task)



def add_task():
    desc = input("Description: ")
    task = Task(desc)
    tasks.append(task)
    print("Task Added")

def update_task():

    id = int(input("Enter ID: "))

    for task in tasks:
        if task.id == id:
            desc = input("New Description: ")
            task.description = desc
            print(task.description)
            print("Task Updated")
            break
        else:
            print("ID not found")

def status_task():
    id = int(input("Enter ID: "))

    for task in tasks:
        if task.id == id:
            status = input("Task Status: (In progress, Done)")
            if status != "Done" and status != "In progress":
                print("wrong status")
                break
            task.status = status
            print(f"Task id: {id} - Status Updated")
            break
        else:
            print("ID not found")

def delete_task():
    id = int(input("Enter ID: "))

    for task in tasks:
        if task.id == id:
            tasks.remove(task)
            print(f"Task id: {id} Status Updated")
            break
        else:
            print("ID not found")

def list_tasks():
    print("1 - List of Tasks")
    print("2 - List done")
    print("3 - List to do")
    print("4 - List in progress")
    option = int(input("> "))
    if option == 1:
        for task in tasks:
            print(task)
    if option == 2:
        for task in tasks:
            if task.status == "Done":
                print(task)
    if option == 3:
        for task in tasks:
            if task.status == "ToDo":
                print(task)
    if option == 4:
        for task in tasks:
            if task.status == "In progress":
                print(task)


while True:
    print("\nAvailable commands:")
    print("1 - Add task")
    print("2 - Update tasks")
    print("3 - Delete task")
    print("4 - Update task status")
    print("5 - List tasks")
    print("0 - Exit")

    command = input("Choose command: ")

    if command == "1":
        add_task()
    elif command == "2":
        update_task()
    elif command == "3":
        delete_task()
    elif command == "4":
        status_task()
    elif command == "5":
        list_tasks()
    elif command == "0":
        print("Exit")

        task_data = []

        for task in tasks:
            task_data.append(task.to_dict())

        with open("data.json", "w", encoding="utf-8") as file:
            json.dump(task_data, file, ensure_ascii=False, indent=4)
        break
    else:
        print("Unknown command")


