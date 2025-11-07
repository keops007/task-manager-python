import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from database import TaskDatabase
from datetime import datetime

class TaskManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Task Manager")
        self.root.geometry("900x650")
        self.root.minsize(800, 600)

        # Inițializează baza de date
        self.db = TaskDatabase()

        # Configurare stil
        self.setup_styles()

        # Creează interfața
        self.create_widgets()

        # Încarcă task-urile
        self.refresh_tasks()

    def setup_styles(self):
        """Configurează stilurile pentru interfață"""
        style = ttk.Style()
        style.theme_use('clam')

        # Stil pentru butoane
        style.configure('Action.TButton', font=('Segoe UI', 10), padding=5)
        style.configure('Add.TButton', font=('Segoe UI', 11, 'bold'), padding=8)

        # Culori
        self.colors = {
            'high': '#ff6b6b',
            'normal': '#4ecdc4',
            'low': '#95e1d3',
            'completed': '#a8dadc'
        }

    def create_widgets(self):
        """Creează toate widget-urile interfeței"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configurare grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)

        # --- Header cu statistici ---
        self.create_header(main_frame)

        # --- Bară de control ---
        self.create_control_bar(main_frame)

        # --- Lista de task-uri ---
        self.create_task_list(main_frame)

        # --- Zona de input ---
        self.create_input_area(main_frame)

    def create_header(self, parent):
        """Creează header-ul cu statistici"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        # Titlu
        title_label = ttk.Label(header_frame, text="📋 Task Manager",
                                font=('Segoe UI', 18, 'bold'))
        title_label.pack(side=tk.LEFT)

        # Frame pentru statistici
        stats_frame = ttk.Frame(header_frame)
        stats_frame.pack(side=tk.RIGHT)

        # Labels pentru statistici
        self.stats_label = ttk.Label(stats_frame, text="",
                                     font=('Segoe UI', 10))
        self.stats_label.pack()

    def create_control_bar(self, parent):
        """Creează bara de control cu filtre și butoane"""
        control_frame = ttk.Frame(parent)
        control_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        # Filtre
        ttk.Label(control_frame, text="Filtrare:", font=('Segoe UI', 10)).pack(side=tk.LEFT, padx=(0, 5))

        self.filter_var = tk.StringVar(value="all")
        filters = [("Toate", "all"), ("Active", "active"), ("Finalizate", "completed")]

        for text, value in filters:
            ttk.Radiobutton(control_frame, text=text, variable=self.filter_var,
                           value=value, command=self.refresh_tasks).pack(side=tk.LEFT, padx=2)

        # Separator
        ttk.Separator(control_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10)

        # Căutare
        ttk.Label(control_frame, text="Căutare:", font=('Segoe UI', 10)).pack(side=tk.LEFT, padx=(0, 5))
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.refresh_tasks())

        search_entry = ttk.Entry(control_frame, textvariable=self.search_var, width=20)
        search_entry.pack(side=tk.LEFT, padx=2)

        # Butoane acțiuni
        ttk.Button(control_frame, text="🗑️ Șterge finalizate",
                  command=self.delete_completed, style='Action.TButton').pack(side=tk.RIGHT, padx=2)

        ttk.Button(control_frame, text="🔄 Reîmprospătează",
                  command=self.refresh_tasks, style='Action.TButton').pack(side=tk.RIGHT, padx=2)

    def create_task_list(self, parent):
        """Creează lista de task-uri cu scrollbar"""
        list_frame = ttk.Frame(parent)
        list_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)

        # Canvas și scrollbar
        canvas = tk.Canvas(list_frame, bg='#f8f9fa', highlightthickness=0)
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=canvas.yview)

        self.tasks_container = ttk.Frame(canvas)
        self.tasks_container.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.tasks_container, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        # Bind pentru scroll cu mouse wheel
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

    def create_input_area(self, parent):
        """Creează zona de input pentru task-uri noi"""
        input_frame = ttk.LabelFrame(parent, text="Adaugă task nou", padding="10")
        input_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 0))

        # Descriere
        ttk.Label(input_frame, text="Descriere:", font=('Segoe UI', 10)).grid(row=0, column=0, sticky=tk.W, pady=2)
        self.task_entry = ttk.Entry(input_frame, font=('Segoe UI', 11), width=50)
        self.task_entry.grid(row=0, column=1, columnspan=2, sticky=(tk.W, tk.E), padx=5, pady=2)
        self.task_entry.bind('<Return>', lambda e: self.add_task())

        # Prioritate
        ttk.Label(input_frame, text="Prioritate:", font=('Segoe UI', 10)).grid(row=1, column=0, sticky=tk.W, pady=2)
        self.priority_var = tk.StringVar(value="normal")
        priority_combo = ttk.Combobox(input_frame, textvariable=self.priority_var,
                                      values=["low", "normal", "high"], state="readonly", width=15)
        priority_combo.grid(row=1, column=1, sticky=tk.W, padx=5, pady=2)

        # Categorie
        ttk.Label(input_frame, text="Categorie:", font=('Segoe UI', 10)).grid(row=1, column=2, sticky=tk.W, padx=(10, 0), pady=2)
        self.category_var = tk.StringVar(value="general")
        category_combo = ttk.Combobox(input_frame, textvariable=self.category_var,
                                      values=["general", "work", "personal", "urgent", "study"], width=15)
        category_combo.grid(row=1, column=3, sticky=tk.W, padx=5, pady=2)

        # Buton adăugare
        ttk.Button(input_frame, text="➕ Adaugă Task", command=self.add_task,
                  style='Add.TButton').grid(row=1, column=4, padx=(10, 0), pady=2)

        input_frame.columnconfigure(1, weight=1)

    def create_task_widget(self, task):
        """Creează widget-ul pentru un task individual"""
        # Frame pentru task
        priority_color = self.colors.get(task['priority'], self.colors['normal'])
        if task['completed']:
            priority_color = self.colors['completed']

        task_frame = tk.Frame(self.tasks_container, bg='white', relief=tk.RAISED, borderwidth=1)
        task_frame.pack(fill=tk.X, padx=5, pady=3)

        # Bară de culoare pentru prioritate
        priority_bar = tk.Frame(task_frame, bg=priority_color, width=5)
        priority_bar.pack(side=tk.LEFT, fill=tk.Y)

        # Container pentru conținut
        content_frame = tk.Frame(task_frame, bg='white')
        content_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=8)

        # Checkbox pentru completare
        completed_var = tk.BooleanVar(value=task['completed'])
        check = tk.Checkbutton(content_frame, variable=completed_var, bg='white',
                              command=lambda: self.toggle_task(task['id'], completed_var.get()))
        check.pack(side=tk.LEFT, padx=(0, 8))

        # Informații task
        info_frame = tk.Frame(content_frame, bg='white')
        info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Descriere
        desc_font = ('Segoe UI', 11, 'overstrike' if task['completed'] else 'normal')
        desc_label = tk.Label(info_frame, text=task['description'], font=desc_font,
                             bg='white', anchor=tk.W, fg='#6c757d' if task['completed'] else '#212529')
        desc_label.pack(fill=tk.X)

        # Detalii (prioritate, categorie, dată)
        details = f"🏷️ {task['category']} | ⚡ {task['priority']} | 📅 {task['created_at']}"
        details_label = tk.Label(info_frame, text=details, font=('Segoe UI', 9),
                                bg='white', fg='#6c757d', anchor=tk.W)
        details_label.pack(fill=tk.X)

        # Butoane acțiuni
        actions_frame = tk.Frame(task_frame, bg='white')
        actions_frame.pack(side=tk.RIGHT, padx=5)

        # Buton editare
        edit_btn = tk.Button(actions_frame, text="✏️", command=lambda: self.edit_task(task['id']),
                           bg='#ffc107', fg='white', font=('Segoe UI', 10, 'bold'),
                           relief=tk.FLAT, cursor='hand2', padx=8, pady=2)
        edit_btn.pack(side=tk.LEFT, padx=2)

        # Buton ștergere
        delete_btn = tk.Button(actions_frame, text="🗑️", command=lambda: self.delete_task(task['id']),
                              bg='#dc3545', fg='white', font=('Segoe UI', 10, 'bold'),
                              relief=tk.FLAT, cursor='hand2', padx=8, pady=2)
        delete_btn.pack(side=tk.LEFT, padx=2)

    def add_task(self):
        """Adaugă un task nou"""
        description = self.task_entry.get().strip()

        if not description:
            messagebox.showwarning("Atenție", "Descrierea nu poate fi goală!")
            return

        priority = self.priority_var.get()
        category = self.category_var.get()

        self.db.add_task(description, priority, category)

        # Resetează câmpurile
        self.task_entry.delete(0, tk.END)
        self.priority_var.set("normal")
        self.category_var.set("general")

        self.refresh_tasks()
        messagebox.showinfo("Succes", "Task adăugat cu succes!")

    def edit_task(self, task_id):
        """Editează un task existent"""
        task = self.db.get_task_by_id(task_id)
        if not task:
            return

        # Dialog pentru editare
        dialog = tk.Toplevel(self.root)
        dialog.title("Editează Task")
        dialog.geometry("500x200")
        dialog.transient(self.root)
        dialog.grab_set()

        # Centrează dialogul
        dialog.geometry(f"+{self.root.winfo_x() + 200}+{self.root.winfo_y() + 150}")

        ttk.Label(dialog, text="Descriere:", font=('Segoe UI', 10)).grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        desc_entry = ttk.Entry(dialog, font=('Segoe UI', 11), width=40)
        desc_entry.insert(0, task['description'])
        desc_entry.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(dialog, text="Prioritate:", font=('Segoe UI', 10)).grid(row=1, column=0, sticky=tk.W, padx=10, pady=10)
        priority_var = tk.StringVar(value=task['priority'])
        priority_combo = ttk.Combobox(dialog, textvariable=priority_var,
                                      values=["low", "normal", "high"], state="readonly", width=15)
        priority_combo.grid(row=1, column=1, sticky=tk.W, padx=10, pady=10)

        ttk.Label(dialog, text="Categorie:", font=('Segoe UI', 10)).grid(row=2, column=0, sticky=tk.W, padx=10, pady=10)
        category_var = tk.StringVar(value=task['category'])
        category_combo = ttk.Combobox(dialog, textvariable=category_var,
                                      values=["general", "work", "personal", "urgent", "study"], width=15)
        category_combo.grid(row=2, column=1, sticky=tk.W, padx=10, pady=10)

        def save_changes():
            new_desc = desc_entry.get().strip()
            if not new_desc:
                messagebox.showwarning("Atenție", "Descrierea nu poate fi goală!")
                return

            self.db.update_task(task_id, new_desc, priority_var.get(), category_var.get())
            self.refresh_tasks()
            dialog.destroy()
            messagebox.showinfo("Succes", "Task actualizat cu succes!")

        button_frame = ttk.Frame(dialog)
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)

        ttk.Button(button_frame, text="💾 Salvează", command=save_changes).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="❌ Anulează", command=dialog.destroy).pack(side=tk.LEFT, padx=5)

    def toggle_task(self, task_id, completed):
        """Marchează/demarchează un task ca finalizat"""
        if completed:
            self.db.complete_task(task_id)
        else:
            self.db.uncomplete_task(task_id)

        self.refresh_tasks()

    def delete_task(self, task_id):
        """Șterge un task"""
        if messagebox.askyesno("Confirmare", "Ești sigur că vrei să ștergi acest task?"):
            self.db.delete_task(task_id)
            self.refresh_tasks()
            messagebox.showinfo("Succes", "Task șters cu succes!")

    def delete_completed(self):
        """Șterge toate task-urile finalizate"""
        if messagebox.askyesno("Confirmare", "Ești sigur că vrei să ștergi toate task-urile finalizate?"):
            count = self.db.delete_completed_tasks()
            self.refresh_tasks()
            messagebox.showinfo("Succes", f"{count} task-uri finalizate au fost șterse!")

    def refresh_tasks(self):
        """Reîmprospătează lista de task-uri"""
        # Șterge task-urile existente
        for widget in self.tasks_container.winfo_children():
            widget.destroy()

        # Obține task-urile în funcție de filtru și căutare
        search_query = self.search_var.get().strip()

        if search_query:
            tasks = self.db.search_tasks(search_query)
        else:
            tasks = self.db.get_all_tasks()

        # Filtrare
        filter_type = self.filter_var.get()
        if filter_type == "active":
            tasks = [t for t in tasks if not t['completed']]
        elif filter_type == "completed":
            tasks = [t for t in tasks if t['completed']]

        # Creează widget-uri pentru task-uri
        if tasks:
            for task in tasks:
                self.create_task_widget(task)
        else:
            no_tasks_label = tk.Label(self.tasks_container,
                                     text="📭 Nu există task-uri de afișat",
                                     font=('Segoe UI', 14), fg='#6c757d', bg='#f8f9fa')
            no_tasks_label.pack(expand=True, pady=50)

        # Actualizează statisticile
        self.update_statistics()

    def update_statistics(self):
        """Actualizează statisticile afișate"""
        stats = self.db.get_statistics()
        stats_text = f"📊 Total: {stats['total']} | ✅ Finalizate: {stats['completed']} | ⏳ Active: {stats['pending']} | 📈 {stats['completion_rate']:.1f}%"
        self.stats_label.config(text=stats_text)


def main():
    root = tk.Tk()
    app = TaskManagerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
