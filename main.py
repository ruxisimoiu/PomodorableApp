import customtkinter as ctk
from ui.login_page import LoginPage
from ui.menu_page import MenuPage
from ui.calendar_page import CalendarPage
from ui.tasks_page import TasksPage
from ui.timer_page import TimerPage
from ui.translate_popup import TranslatePopup
import sqlite3
import os

ctk.set_appearance_mode("Light")

class PomodoroApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Pomodoro")
        self.geometry("800x600")
        self.configure(fg_color="#FFF0F6")
        try: self.after(0, lambda: self.state('zoomed'))
        except: pass

        self.active_user = "Guest"

        self.users_db = {}
        self.init_users_db()  

        self.route = "LOGIN"
        self.update_route()

    def init_users_db(self):
        self.conn_users = sqlite3.connect("users.db")
        self.cursor_users = self.conn_users.cursor()
        self.cursor_users.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL
            )
        """)
        self.conn_users.commit()
        self.cursor_users.execute("SELECT username, password FROM users")
        rows = self.cursor_users.fetchall()
        self.users_db = {row[0]: row[1] for row in rows}

    def add_user_to_db(self, username, password):
        try:
            self.cursor_users.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            self.conn_users.commit()
            self.users_db[username] = password
            return True
        except sqlite3.IntegrityError:
            return False

    def update_route(self):
        if self.route == "LOGIN":
            self.show_login()
        elif self.route == "MENU_GUEST":
            self.show_menu_guest()
        elif self.route == "MENU_USER": 
            self.show_menu_user()
        elif self.route == "CALENDAR":
            self.show_calendar()
        elif self.route == "TASKS":
            self.show_tasks()
        elif self.route == "TIMER":
            self.show_timer_page()
        elif self.route == "TRANSLATOR":
            self.show_translator_page()

    def clear_screen(self):
        for widget in self.winfo_children():
            widget.destroy()
    
    def show_login(self):
        self.clear_screen()
        self.current_page = LoginPage(self)
        self.current_page.pack(fill="both", expand=True)

    def show_menu_guest(self):
        self.clear_screen()
        self.current_page = MenuPage(self, username="Guest")
        self.current_page.pack(fill="both", expand=True)

    def show_menu_user(self):
        self.clear_screen()
        self.current_page = MenuPage(self, username=self.active_user)
        self.current_page.pack(fill="both", expand=True)

    def show_calendar(self):
        self.clear_screen()
        self.current_page = CalendarPage(self)
        self.current_page.pack(fill="both", expand=True)
       
    def show_tasks(self, selected_date=None):
        self.clear_screen()
        self.current_page = TasksPage(self, selected_date=selected_date)
        self.current_page.pack(fill="both", expand=True)

    def show_timer_page(self):
        self.clear_screen()
        self.current_page = TimerPage(self)
        self.current_page.pack(fill="both", expand=True)

    def show_translator_page(self):
        TranslatePopup(self)

if __name__ == "__main__":
    app = PomodoroApp()
    app.mainloop()
