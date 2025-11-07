import json
import os
from datetime import datetime

class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        """Încarcă task-urile din fișier"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    self.tasks = json.load(f)
            except json.JSONDecodeError:
                self.tasks = []
        else:
            self.tasks = []

    def save_tasks(self):
        """Salvează task-urile în fișier"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=2)

    def add_task(self, description):
        """Adaugă un task nou"""
        task = {
            'id': len(self.tasks) + 1,
            'description': description,
            'completed': False,
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"✓ Task adăugat: {description}")

    def view_tasks(self):
        """Afișează toate task-urile"""
        if not self.tasks:
            print("\nNu există task-uri!")
            return

        print("\n" + "="*60)
        print("LISTA DE TASK-URI")
        print("="*60)

        for task in self.tasks:
            status = "✓" if task['completed'] else "○"
            print(f"{status} [{task['id']}] {task['description']}")
            print(f"   Creat: {task['created_at']}")
            if task['completed']:
                print(f"   Finalizat: {task.get('completed_at', 'N/A')}")
            print("-"*60)

    def complete_task(self, task_id):
        """Marchează un task ca finalizat"""
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = True
                task['completed_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.save_tasks()
                print(f"✓ Task #{task_id} marcat ca finalizat!")
                return
        print(f"✗ Task #{task_id} nu a fost găsit!")

    def delete_task(self, task_id):
        """Șterge un task"""
        for i, task in enumerate(self.tasks):
            if task['id'] == task_id:
                deleted_task = self.tasks.pop(i)
                self.save_tasks()
                print(f"✓ Task șters: {deleted_task['description']}")
                return
        print(f"✗ Task #{task_id} nu a fost găsit!")

    def clear_completed(self):
        """Șterge toate task-urile finalizate"""
        initial_count = len(self.tasks)
        self.tasks = [task for task in self.tasks if not task['completed']]
        deleted_count = initial_count - len(self.tasks)
        self.save_tasks()
        print(f"✓ {deleted_count} task-uri finalizate au fost șterse!")


def print_menu():
    """Afișează meniul"""
    print("\n" + "="*60)
    print("TASK MANAGER")
    print("="*60)
    print("1. Adaugă task")
    print("2. Vezi toate task-urile")
    print("3. Marchează task ca finalizat")
    print("4. Șterge task")
    print("5. Șterge task-urile finalizate")
    print("6. Ieșire")
    print("="*60)


def main():
    manager = TaskManager()

    while True:
        print_menu()
        choice = input("\nAlege o opțiune (1-6): ").strip()

        if choice == '1':
            description = input("Descrierea task-ului: ").strip()
            if description:
                manager.add_task(description)
            else:
                print("✗ Descrierea nu poate fi goală!")

        elif choice == '2':
            manager.view_tasks()

        elif choice == '3':
            manager.view_tasks()
            try:
                task_id = int(input("\nID-ul task-ului de finalizat: "))
                manager.complete_task(task_id)
            except ValueError:
                print("✗ ID invalid!")

        elif choice == '4':
            manager.view_tasks()
            try:
                task_id = int(input("\nID-ul task-ului de șters: "))
                manager.delete_task(task_id)
            except ValueError:
                print("✗ ID invalid!")

        elif choice == '5':
            confirm = input("Ești sigur că vrei să ștergi toate task-urile finalizate? (da/nu): ").strip().lower()
            if confirm == 'da':
                manager.clear_completed()

        elif choice == '6':
            print("\nLa revedere!")
            break

        else:
            print("✗ Opțiune invalidă! Alege între 1-6.")


if __name__ == "__main__":
    main()
