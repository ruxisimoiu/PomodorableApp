import customtkinter as ctk
from tkcalendar import Calendar
from tkinter import simpledialog
import sqlite3
from datetime import datetime

class CalendarPage(ctk.CTkFrame):
    DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y"]

    def __init__(self, master):
        super().__init__(master, fg_color="#FFE6F2")
        self.app = master
        self.selected_date = None

        title = ctk.CTkLabel(self, text="Pomodoro Calendar", font=("Arial", 28, "bold"), text_color="#C04C85")
        title.pack(pady=(15, 5))

        self.cal = Calendar(
            self,
            selectmode="day",
            font=("Arial", 15),
            headersfont=("Arial", 14, "bold"),
            locale="en_US",
            background="#FFE6F2",
            foreground="#2E2E2E",
            headersbackground="#C04C85",
            headersforeground="white",
            selectbackground="#D65A92",
            selectforeground="white",
            normalbackground="#FFF0F6",
            weekendbackground="#FFD1E6",
            weekendforeground="#B03A6E",
            othermonthbackground="#F8DCE8",
            othermonthforeground="#B03A6E",
            bordercolor="#C04C85",
            showweeknumbers=False
        )
        self.cal.pack(expand=True, fill="both", padx=25, pady=(25, 10))

        buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        buttons_frame.pack(pady=(0, 20))

        self.add_button = ctk.CTkButton(
            buttons_frame,
            text="➕ Select Date",
            font=("Arial", 16, "bold"),
            fg_color="#C04C85",
            hover_color="#A83E72",
            height=40,
            command=self.open_event_dialog
        )
        self.add_button.pack(side="left", padx=10)

        self.btn_back = ctk.CTkButton(
            buttons_frame,
            text="⬅ Back",
            font=("Arial", 16, "bold"),
            fg_color="#C04C85",
            hover_color="#A83E72",
            text_color="white",
            height=40,
            command=self.app.show_menu_guest
        )
        self.btn_back.pack(side="left", padx=10)

        self.conn = sqlite3.connect("events.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS events (
                date TEXT,
                event TEXT
            )
        """)
        self.conn.commit()

        self.load_events()
        self.cal.bind("<<CalendarSelected>>", self.on_date_selected)

    def parse_date(self, date_str):
        for fmt in self.DATE_FORMATS:
            try:
                return datetime.strptime(date_str, fmt).date()
            except ValueError:
                continue
        return None

    def on_date_selected(self, _):
        selected = self.cal.get_date()
        self.selected_date = self.parse_date(selected)

    def open_event_dialog(self):
        if not self.selected_date:
            return
        date_str = self.selected_date.strftime("%Y-%m-%d")
        text = simpledialog.askstring("Event", f"Event for {date_str}:")
        if text and text.strip():
            self.cursor.execute("INSERT INTO events (date, event) VALUES (?, ?)", (date_str, text))
            self.conn.commit()
            self.cal.calevent_create(self.selected_date, text, "event")
        self.app.show_tasks(date=date_str)

    def load_events(self):
        self.cursor.execute("SELECT date, event FROM events")
        for date_str, text in self.cursor.fetchall():
            date_obj = self.parse_date(date_str)
            if date_obj:
                self.cal.calevent_create(date_obj, text, "event")
        self.cal.tag_config("event", background="#C04C85", foreground="white")

    def __del__(self):
        try:
            self.conn.close()
        except:
            pass
