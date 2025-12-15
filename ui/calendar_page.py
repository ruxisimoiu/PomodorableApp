import customtkinter as ctk
from tkcalendar import Calendar
from tkinter import simpledialog
import sqlite3
from datetime import datetime


class CalendarPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#FFE6F2")
        self.pack(expand=True, fill="both")

        self.selected_date = None

        # ================= TITLU =================
        title = ctk.CTkLabel(
            self,
            text="📅 Calendar Pomodoro",
            font=("Arial", 28, "bold"),
            text_color="#C04C85"
        )
        title.pack(pady=(15, 5))

        # ================= CONTAINER =================
        calendar_wrapper = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=20
        )
        calendar_wrapper.pack(
            expand=True,
            fill="both",
            padx=30,
            pady=(20, 10)
        )

        # ================= CALENDAR =================
        self.cal = Calendar(
            calendar_wrapper,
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

        self.cal.pack(expand=True, fill="both", padx=25, pady=25)

        # ================= BUTON =================
        self.add_button = ctk.CTkButton(
            self,
            text="➕ Select date",
            font=("Arial", 18, "bold"),
            fg_color="#C04C85",
            hover_color="#A83E72",
            height=45,
            command=self.open_event_dialog
        )
        self.add_button.pack(pady=(5, 20))

        # ================= DATABASE =================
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

        # doar selectăm data
        self.cal.bind("<<CalendarSelected>>", self.on_date_selected)

    # --------------------------------------------------
    def on_date_selected(self, _):
        selected = self.cal.get_date()
        self.selected_date = datetime.strptime(selected, "%m/%d/%Y").date()

    # --------------------------------------------------
    def open_event_dialog(self):
        if not self.selected_date:
            return

        date_db = self.selected_date.strftime("%Y-%m-%d")

        text = simpledialog.askstring(
            "Eveniment",
            f"Eveniment pentru {date_db}:"
        )

        if not text or not text.strip():
            return

        self.cursor.execute(
            "INSERT INTO events (date, event) VALUES (?, ?)",
            (date_db, text)
        )
        self.conn.commit()

        self.cal.calevent_create(
            self.selected_date,
            text,
            "event"
        )

    # --------------------------------------------------
    def load_events(self):
        self.cursor.execute("SELECT date, event FROM events")
        rows = self.cursor.fetchall()

        for date_str, text in rows:
            try:
                date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                date_obj = datetime.strptime(date_str, "%m/%d/%Y").date()

            self.cal.calevent_create(date_obj, text, "event")

        self.cal.tag_config(
            "event",
            background="#C04C85",
            foreground="white"
        )

    # --------------------------------------------------
    def __del__(self):
        try:
            self.conn.close()
        except:
            pass
