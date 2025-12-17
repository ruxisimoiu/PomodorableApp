import customtkinter as ctk
from ui.login_page import LoginPage
from ui.menu_page import MenuPage
from ui.calendar_page import CalendarPage
from ui.tasks_page import TasksPage
from ui.timer_page import TimerPage
from ui.translate_popup import TranslatePopup
import sqlite3
import os
import requests
import time
from datetime import datetime

ctk.set_appearance_mode("Light")

class PomodoroApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        #creeare fereastra
        self.title("Pomodoro")
        self.geometry("800x600")
        self.configure(fg_color="#FFF0F6")

        #HEADER PENTRU VREME:
        self.API_KEY = "cfe40a7582976c06935253b5d72c7d6b"
        self.CITY = "Bucharest"

        # HEADER
        self.header_frame = ctk.CTkFrame(self, fg_color="#FFF0F6", height=50, corner_radius=0)
        self.header_frame.pack(side="top", fill="x", padx=20, pady=10)

        # 1. pomodorable
        self.logo_label = ctk.CTkLabel(self.header_frame, text="Pomodorable", 
                                       font=("Arial", 24, "bold"), text_color="#A83E72")
        self.logo_label.pack(side="left")

        # clock si time
        self.info_container = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        self.info_container.pack(side="right")
        self.time_label = ctk.CTkLabel(self.info_container, text="", 
                                       font=("Arial", 18, "bold"), text_color="#333333")
        self.time_label.pack(side="left", padx=20)

        #vremea;
        self.weather_label = ctk.CTkLabel(self.info_container, text="Se încarcă vremea...", 
                                          font=("Arial", 16), text_color="#D65A92")
        self.weather_label.pack(side="left", padx=10)

        # update clock
        self.update_clock()
        self.update_weather()

        self.active_user = "Guest"
        self.users_db = {}
        self.init_users_db()  

        #pornim aplicatia maximizat
        try: self.after(0, lambda: self.state('zoomed'))
        except: pass

        #VARIABILA PENTRU USER DEFAULT
        self.active_user = "Guest"

        #BAZA DE DATE PENTRU USERI
        self.users_db = {}
        self.init_users_db()  

        #PRIMA PAGINA CARE TREBUIE SA APARA IN aplicatie e login
        self.route = "LOGIN"
        self.update_route()

    def update_clock(self):
        current_time = time.strftime("%H:%M:%S")
        current_date = datetime.now().strftime("%a, %d %b")
        self.time_label.configure(text=f"{current_time}  |  {current_date}")
        self.after(1000, self.update_clock) # Update la fiecare secundă

    def update_weather(self):
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={self.CITY}&appid={self.API_KEY}&units=metric&lang=ro"
            response = requests.get(url, timeout=5).json()
            
            if "main" in response:
                temp = int(response['main']['temp'])
                desc = response['weather'][0]['description'].capitalize()
                self.weather_label.configure(text=f"{temp}°C, {desc}")
            else:
                self.weather_label.configure(text="Eroare API")
        except Exception:
            self.weather_label.configure(text="Vreme indisponibilă")
        
        self.after(1800000, self.update_weather)

    #functie initializare baza de date:
    def init_users_db(self):
        self.conn_users = sqlite3.connect("users.db")
        self.cursor_users = self.conn_users.cursor()
        #creeare conexiune cu fisierul users.db, facand un dictionar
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

    #adaugam in data de baze
    def add_user_to_db(self, username, password):
        try:
            self.cursor_users.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            self.conn_users.commit()
            self.users_db[username] = password
            return True
        except sqlite3.IntegrityError:
            return False

    #modificare pagina 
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

    #apelare metoda pentru fiecare task;
    def clear_screen(self):
        for widget in self.winfo_children():
            if widget != self.header_frame:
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