import customtkinter as ctk
from tkcalendar import Calendar

class CalendarPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#FFF0F6")  # fundal roz deschis
        self.label = ctk.CTkLabel(self, text="Calendar Pomodoro", font=("Arial", 24))
        self.label.pack(pady=20)

        # Calendar Tkinter
        self.cal = Calendar(self, selectmode='day', background="white", foreground="black", borderwidth=2)
        self.cal.pack(pady=20, padx=20)

        # Buton pentru a lua data selectată
        self.btn = ctk.CTkButton(self, text="Select Date", command=self.print_date)
        self.btn.pack(pady=10)

    def print_date(self):
        print("Data selectată:", self.cal.get_date())
