import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"

# Color codes (for stylish CLI)
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'

class TaskManager:
    def __init__(self):
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        return []

    def save_tasks(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.tasks, file, indent=4)

    def add_task(self):
        title = input("Enter task: ")
        priority = input("Priority (High/Medium/Low): ").capitalize()
        due_date = input("Due Date (YYYY-MM-DD): ")

        task = {
            "title": title,
            "priority": priority,
            "due_date": due_date,
            "done": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        self.tasks.append(task)
        self.save_tasks()
        print(Colors.GREEN + "✅ Task Added!" + Colors.END)

    def view_tasks(self):
        if not self.tasks:
            print(Colors.RED + "No tasks found!" + Colors.END)
            return

        print(Colors.HEADER + "\n📋 Your Tasks:\n" + Colors.END)

        for i, t in enumerate(self.tasks, 1):
            status = "✔" if t["done"] else "✘"

            # Priority color
            if t["priority"] == "High":
                color = Colors.RED
            elif t["priority"] == "Medium":
                color = Colors.YELLOW
            else:
                color = Colors.GREEN

            print(f"{i}. [{status}] {t['title']}")
            print(f"   Priority: {color}{t['priority']}{Colors.END}")
            print(f"   Due: {t['due_date']} | Created: {t['created_at']}\n")

    def mark_done(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number: ")) - 1
            self.tasks[index]["done"] = True
            self.save_tasks()
            print(Colors.GREEN + "✔ Task Completed!" + Colors.END)
        except:
            print(Colors.RED + "Invalid input!" + Colors.END)

    def delete_task(self):
        self.view_tasks()
        try:
            index = int(input("Enter task number: ")) - 1
            removed = self.tasks.pop(index)
            self.save_tasks()
            print(Colors.YELLOW + f"Deleted: {removed['title']}" + Colors.END)
        except:
            print(Colors.RED + "Invalid input!" + Colors.END)

    def search_task(self):
        keyword = input("Search keyword: ").lower()
        found = [t for t in self.tasks if keyword in t["title"].lower()]

        if not found:
            print(Colors.RED + "No matching tasks!" + Colors.END)
            return

        print(Colors.BLUE + "\n🔍 Search Results:\n" + Colors.END)
        for t in found:
            print(f"- {t['title']} ({t['priority']})")

    def show_progress(self):
        total = len(self.tasks)
        done = sum(1 for t in self.tasks if t["done"])

        if total == 0:
            print("No tasks yet.")
            return

        percent = int((done / total) * 100)
        bar = "█" * (percent // 10) + "-" * (10 - percent // 10)

        print(f"\nProgress: [{bar}] {percent}% ({done}/{total})\n")


def main():
    manager = TaskManager()

    while True:
        print(Colors.HEADER + "\n==== 🚀 PRO TO-DO MENU ====" + Colors.END)
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark as Done")
        print("4. Delete Task")
        print("5. Search Task")
        print("6. Show Progress")
        print("7. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            manager.view_tasks()
        elif choice == "2":
            manager.add_task()
        elif choice == "3":
            manager.mark_done()
        elif choice == "4":
            manager.delete_task()
        elif choice == "5":
            manager.search_task()
        elif choice == "6":
            manager.show_progress()
        elif choice == "7":
            print(Colors.GREEN + "Goodbye 👋" + Colors.END)
            break
        else:
            print(Colors.RED + "Invalid choice!" + Colors.END)


if __name__ == "__main__":
    main()