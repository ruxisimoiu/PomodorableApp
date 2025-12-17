import customtkinter as ctk
import sqlite3
from datetime import datetime

class TasksPage(ctk.CTkFrame):
    def __init__(self, master, selected_date=None):
        super().__init__(master, fg_color="#FFEAF1")
        self.master = master
        self.selected_task = None
        if selected_date:
            self.selected_date = selected_date
        else:
            self.selected_date = datetime.now().strftime("%Y-%m-%d")

        self.conn = sqlite3.connect("tasks.db")
        self.cursor = self.conn.cursor()
        self.creezTabel()

        # daca intru din meniu afisez taskurile pentru ziua curenta
        # daca intru din calendar afisez task uri pentru ziua selectata
        self.tasks = self.incarcTasks()
        if self.selected_date:
            filtered_tasks = []
            for t in self.tasks:
                if not t["deadline"]:
                    continue
                try:
                    t_date = datetime.strptime(t["deadline"], "%m/%d/%Y").strftime("%Y-%m-%d")
                except ValueError:
                    try:
                        t_date = datetime.strptime(t["deadline"], "%m/%d/%y").strftime("%Y-%m-%d")
                    except ValueError:
                        t_date = None
                if t_date == self.selected_date:
                    filtered_tasks.append(t)
            self.tasks = filtered_tasks

        
        self.completedTasks = [t for t in self.tasks if t["completed"]]

        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.left_frame = ctk.CTkFrame(self.main_frame, fg_color="#FF80BF", width=300)
        self.left_frame.pack(side="left", fill="y", padx=(0,10))
        self.left_frame.pack_propagate(False)

        self.left_title = ctk.CTkLabel(
            self.left_frame, text="Tasks", font=("Arial", 20, "bold"), text_color="white"
        )
        self.left_title.pack(pady=(10,5))

        self.separator = ctk.CTkFrame(self.left_frame, fg_color="white", height=2)
        self.separator.pack(fill="x", padx=10, pady=(0,10))

        self.task_list_frame = ctk.CTkScrollableFrame(self.left_frame, fg_color="#FF80BF", border_width=0)
        self.task_list_frame.pack(fill="both", expand=True, pady=(0,10))

        # buton pentru adaugarea unui task, cu campurile respective

        self.butonAddTask = ctk.CTkButton(
            self.left_frame,
            text="Add Task",
            fg_color="#FFB3D9",
            hover_color="#FF99CC",
            text_color="#333333",
            corner_radius=25,
            font=("Arial", 14, "bold"),
            command=lambda: self.open_task_details_popup(new_task=True)
        )
        self.butonAddTask.pack(pady=5, padx=10)

        self.right_frame = ctk.CTkFrame(self.main_frame, fg_color="white")
        self.right_frame.pack(side="left", fill="both", expand=True)
        self.right_frame.pack_propagate(False)

        if self.selected_date:
            try:
                display_date = datetime.strptime(self.selected_date, "%Y-%m-%d")
                today_str = display_date.strftime("%A, %d %B %Y")
            except ValueError:
                today_str = self.selected_date
        else:
            today_str = datetime.now().strftime("%A, %d %B %Y")
        self.date_label = ctk.CTkLabel(
            self.right_frame,
            text=today_str,
            font=("Arial", 14, "bold"),
            text_color="#FF66B2"
        )
        self.date_label.pack(pady=(10,0))

        self.right_title = ctk.CTkLabel(
            self.right_frame, text="Task Details", font=("Arial", 16, "bold")
        )
        self.right_title.pack(pady=10)

        self.task_detail = ctk.CTkTextbox(self.right_frame, width=400, height=250, font=("Arial", 14))
        self.task_detail.pack(pady=10, padx=10, fill="x")

        self.progress_label = ctk.CTkLabel(self.right_frame, text="Progress:", font=("Arial", 14, "bold"), text_color="#FF66B2")
        self.progress_label.pack(pady=(10,0))
        self.progress_bar = ctk.CTkProgressBar(self.right_frame, width=400, progress_color="#FF66B2")
        self.progress_bar.pack(pady=5, padx=10)
        self.update_progress()

        # asta e ca sa pot sa modific un task deja existent, detaliile despre el

        self.butonAddDetails = ctk.CTkButton(
            self.right_frame,
            text="+",
            width=40,
            height=40,
            corner_radius=20,
            fg_color="#FF80BF",
            hover_color="#FF99CC",
            text_color="white",
            font=("Arial", 20, "bold"),
            command=lambda: self.open_task_details_popup(new_task=False)
        )
        self.butonAddDetails.place(relx=1.0, rely=0.0, anchor="ne", x=-10, y=10)

        self.butonReturn = ctk.CTkButton(
            self.right_frame,
            text="Back",
            fg_color="#D65A92",
            hover_color="#C04C85",
            text_color="white",
            command=self.return_to_menu
        )
        self.butonReturn.pack(pady=10)

        self.butoaneTasks = []
        self.update_task_buttons()

    def creezTabel(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                name TEXT,
                subject TEXT,
                deadline TEXT,
                stages TEXT,
                details TEXT,
                completed INTEGER
            )
        """)
        self.conn.commit()

    # citesc taskul
    def incarcTasks(self):
        self.cursor.execute("SELECT * FROM tasks WHERE username=?", (self.master.active_user,))
        rows = self.cursor.fetchall()
        tasks = []
        for row in rows:
            tasks.append({
                "id": row[0],
                "username": row[1],
                "name": row[2],
                "subject": row[3],
                "deadline": row[4],
                "stages": row[5],
                "details": row[6],
                "completed": bool(row[7])
            })
        return tasks

    # adaug taskul in baza de date
    def salvezTask(self, task):
        if "id" in task:
            self.cursor.execute("""
                UPDATE tasks
                SET name=?, subject=?, deadline=?, stages=?, details=?, completed=?
                WHERE id=?
            """, (task["name"], task["subject"], task["deadline"], task["stages"], task["details"], int(task.get("completed",0)), task["id"]))
        else: 
            self.cursor.execute("""
                INSERT INTO tasks (username, name, subject, deadline, stages, details, completed)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (self.master.active_user, task["name"], task["subject"], task["deadline"], task["stages"], task["details"], int(task.get("completed",0))))
            task["id"] = self.cursor.lastrowid
        self.conn.commit()

    # sterg un task din baza de date
    def stergTask(self, task):
        if "id" in task:
            self.cursor.execute("DELETE FROM tasks WHERE id=?", (task["id"],))
            self.conn.commit()

    # citesc detalii despre task
    def detaliiTask(self, task):
        self.selected_task = task
        self.right_title.configure(text=task["name"])
        self.task_detail.delete("0.0", "end")
        self.task_detail.insert(
            "end",
            f"Subject: {task['subject']}\n"
            f"Deadline: {task['deadline']}\n"
            f"Stages: {task['stages']}\n\n"
            f"Details:\n{task['details']}"
        )

    # popup pentru detalii task
    def open_task_details_popup(self, new_task=False):
        popup = ctk.CTkToplevel(self)
        popup.title("Task Details")
        popup.geometry("480x480")
        popup.configure(fg_color="#FFF0F5")
        popup.resizable(False, False)
        popup.attributes("-topmost", True)

        if new_task:
            temp_task = {"name": "", "subject":"", "deadline":"", "stages":"", "details":"", "completed": False}
        else:
            if not self.selected_task:
                return
            temp_task = self.selected_task

        def create_label_entry(text, default=""):
            ctk.CTkLabel(popup, text=text, text_color="#FF66B2").pack(anchor="w", padx=20, pady=(5,0))
            entry = ctk.CTkEntry(popup, width=400, font=("Arial", 14), text_color="#FF66B2", corner_radius=15)
            entry.pack(padx=20, pady=(0,5))
            entry.insert(0, default)
            return entry

        name_entry = create_label_entry("Task Name:", temp_task["name"])
        name_entry.focus()
        subject_entry = create_label_entry("Subject:", temp_task["subject"])
        deadline_entry = create_label_entry("Deadline:", temp_task["deadline"])
        stages_entry = create_label_entry("Stages:", temp_task["stages"])

        ctk.CTkLabel(popup, text="Details:", text_color="#FF66B2").pack(anchor="w", padx=20, pady=(5,0))
        details_text = ctk.CTkTextbox(popup, width=400, height=120, font=("Arial", 14), text_color="#FF66B2", corner_radius=15)
        details_text.pack(padx=20, pady=(0,10))
        details_text.insert("0.0", temp_task["details"])

        popup.grab_set()

        btn_text = "Add Task" if new_task else "Save"
        def save_task_details():
            temp_task["name"] = name_entry.get()
            temp_task["subject"] = subject_entry.get()
            # temp_task["deadline"] = deadline_entry.get()
            try:
                temp_task["deadline"] = datetime.strptime(deadline_entry.get(), "%m/%d/%Y").strftime("%Y-%m-%d")
            except ValueError:
                try:
                    temp_task["deadline"] = datetime.strptime(deadline_entry.get(), "%m/%d/%y").strftime("%Y-%m-%d")
                except ValueError:
                    temp_task["deadline"] = deadline_entry.get()
            temp_task["stages"] = stages_entry.get()
            temp_task["details"] = details_text.get("0.0", "end").strip()
            self.salvezTask(temp_task)
            if new_task:
                self.tasks.append(temp_task)
            self.update_task_buttons()
            self.detaliiTask(temp_task)
            self.update_progress()
            popup.destroy()

        save_btn = ctk.CTkButton(
            popup,
            text=btn_text,
            fg_color="#FF66B2",
            hover_color="#FF99CC",
            text_color="white",
            font=("Arial", 14, "bold"),
            corner_radius=25,
            command=save_task_details
        )
        save_btn.pack(pady=10)

    def update_task_buttons(self):
        for widget in self.task_list_frame.winfo_children():
            widget.destroy()
        self.butoaneTasks = []

        if not self.tasks:
            ctk.CTkLabel(self.task_list_frame, text="No tasks for today!", text_color="white", font=("Arial", 14, "italic")).pack(pady=5)
        else:
            for task in self.tasks:
                frame = ctk.CTkFrame(self.task_list_frame, fg_color="#FF99CC", corner_radius=15)
                frame.pack(fill="x", pady=5, padx=5)

                task_btn = ctk.CTkButton(
                    frame,
                    text=task["name"],
                    corner_radius=20,
                    fg_color="white",
                    hover_color="#FFD1E6",
                    text_color="#333333",
                    font=("Arial", 14, "bold"),
                    command=lambda t=task: self.detaliiTask(t)
                )
                task_btn.pack(side="left", fill="x", expand=True, padx=(5,2), pady=5)

                check_btn = ctk.CTkButton(
                    frame,
                    text="✓",
                    width=40,
                    height=30,
                    corner_radius=15,
                    fg_color="#66FF66",
                    hover_color="#55CC55",
                    text_color="white",
                    font=("Arial", 14, "bold"),
                    command=lambda t=task: self.complete_task_popup(t)
                )
                check_btn.pack(side="left", padx=2, pady=5)

                delete_btn = ctk.CTkButton(
                    frame,
                    text="❌",
                    width=40,
                    height=30,
                    corner_radius=15,
                    fg_color="#FF6666",
                    hover_color="#CC5555",
                    text_color="white",
                    font=("Arial", 14, "bold"),
                    command=lambda t=task: self.delete_task_popup(t)
                )
                delete_btn.pack(side="left", padx=(2,5), pady=5)

                self.butoaneTasks.append(frame)

    def complete_task_popup(self, task):
        popup = ctk.CTkToplevel(self)
        popup.title("Task Completed")
        popup.geometry("400x180")
        popup.configure(fg_color="#FFF0F5")
        popup.resizable(False, False)
        popup.attributes("-topmost", True)

        main_frame = ctk.CTkFrame(popup, fg_color="#FFF0F5", corner_radius=30)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        ctk.CTkLabel(
            main_frame,
            text=f"Task '{task['name']}' completed successfully!",
            font=("Arial", 14, "bold"),
            text_color="#FF66B2",
            wraplength=360
        ).pack(padx=20, pady=40)

        ok_btn = ctk.CTkButton(
            main_frame,
            text="OK",
            fg_color="#FF66B2",
            hover_color="#FF99CC",
            text_color="white",
            font=("Arial", 14, "bold"),
            corner_radius=25,
            width=80,
            command=lambda: self.complete_task(task, popup)
        )
        ok_btn.pack(pady=10)

        popup.grab_set()

# pot sa marchez un task ca si completat
    def complete_task(self, task, popup):
        task["completed"] = True
        self.salvezTask(task)
        self.completedTasks.append(task)
        if task in self.tasks:
            self.tasks.remove(task)
        self.update_task_buttons()
        self.update_progress()
        if self.selected_task == task:
            self.task_detail.delete("0.0", "end")
            self.right_title.configure(text="Select a task")
        popup.destroy()

# popup sterg task
    def delete_task_popup(self, task):
        popup = ctk.CTkToplevel(self)
        popup.title("Delete Task")
        popup.geometry("400x200")
        popup.configure(fg_color="#FFF0F5")
        popup.resizable(False, False)
        popup.attributes("-topmost", True)

        main_frame = ctk.CTkFrame(popup, fg_color="#FFF0F5", corner_radius=30)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        ctk.CTkLabel(
            main_frame,
            text=f"Are you sure you want to delete task '{task['name']}'?",
            font=("Arial", 14, "bold"),
            text_color="#FF66B2",
            wraplength=360
        ).pack(padx=20, pady=(30,20))

        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(pady=10)

        yes_btn = ctk.CTkButton(
            btn_frame,
            text="Yes",
            fg_color="#FF66B2",
            hover_color="#FF99CC",
            text_color="white",
            font=("Arial", 14, "bold"),
            corner_radius=25,
            width=80,
            command=lambda: self.delete_task(task, popup)
        )
        yes_btn.pack(side="left", padx=10)

        no_btn = ctk.CTkButton(
            btn_frame,
            text="No",
            fg_color="#CCCCCC",
            hover_color="#AAAAAA",
            text_color="white",
            font=("Arial", 14, "bold"),
            corner_radius=25,
            width=80,
            command=popup.destroy
        )
        no_btn.pack(side="left", padx=10)

        popup.grab_set()

        # popup ca sa sterg un task

    def delete_task(self, task, popup):
        self.stergTask(task)
        if task in self.tasks:
            self.tasks.remove(task)
        if task in self.completedTasks:
            self.completedTasks.remove(task)
        self.update_task_buttons()
        self.update_progress()
        if self.selected_task == task:
            self.task_detail.delete("0.0", "end")
            self.right_title.configure(text="Select a task")
        popup.destroy()

# progresul pentru numarul de taskuri completate dintr o zi
    def update_progress(self):
        total = len(self.tasks) + len(self.completedTasks)
        completed = len(self.completedTasks)
        progress = completed / total if total > 0 else 0
        self.progress_bar.set(progress)
        self.progress_label.configure(text=f"Progress: {completed}/{total} tasks completed")

    def return_to_menu(self):
        self.master.route = "MENU_USER"
        self.master.update_route()
