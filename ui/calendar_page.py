import customtkinter as ctk
from tkcalendar import Calendar
from datetime import datetime


class CalendarPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#FFE6F2")
        self.master = master
        self.selected_date = None

        title = ctk.CTkLabel(
            self,
            text="Pomodoro Calendar",
            font=("Arial", 28, "bold"),
            text_color="#C04C85"
        )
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
        self.cal.pack(expand=True, fill="both", padx=30, pady=(20, 10))

        self.cal.bind("<<CalendarSelected>>", self.on_date_selected)

        buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        buttons_frame.pack(pady=(0, 20))

        # buton pentru add
        self.add_button = ctk.CTkButton(
            buttons_frame,
            text="➕ Select Date",
            font=("Arial", 16, "bold"),
            fg_color="#C04C85",
            hover_color="#A83E72",
            text_color="white",
            height=40,
            command=self.open_tasks_for_selected_date
        )
        self.add_button.pack(side="left", padx=10)

        # buton pentru intoarcerea la meniul principal
        self.btn_return = ctk.CTkButton(
            buttons_frame,
            text="⬅ Back",
            font=("Arial", 16, "bold"),
            fg_color="#C04C85",
            hover_color="#A83E72",
            text_color="white",
            height=40,
            command=self.return_to_menu
        )
        self.btn_return.pack(side="left", padx=10)

    def on_date_selected(self, _):
        selected = self.cal.get_date()
        try:
            self.selected_date = datetime.strptime(selected, "%m/%d/%Y").strftime("%Y-%m-%d")
        except ValueError:
            self.selected_date = datetime.strptime(selected, "%m/%d/%y").strftime("%Y-%m-%d")

    # daca selectez o data imi deschide meniul de taskuri pentru ziua selectata

    def open_tasks_for_selected_date(self):
        if not self.selected_date:
            return

        selected_dt = datetime.strptime(self.selected_date, "%Y-%m-%d")
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)

        if selected_dt < today:
            popup = ctk.CTkToplevel(self)
            popup.title("Invalid Date")
            popup.geometry("300x150")
            popup.configure(fg_color="#FFF0F5")
            popup.resizable(False, False)

            ctk.CTkLabel(
                popup,
                text="Cannot create tasks for a past date!",
                font=("Arial", 14, "bold"),
                text_color="#FF66B2",
                wraplength=250
            ).pack(expand=True, pady=30)

            ctk.CTkButton(
                popup,
                text="OK",
                fg_color="#FF66B2",
                hover_color="#FF99CC",
                text_color="white",
                font=("Arial", 12, "bold"),
                command=popup.destroy
            ).pack(pady=10)

            popup.grab_set()
            return
        
        self.master.show_tasks(selected_date=self.selected_date)

    def return_to_menu(self):
        self.master.route = "MENU_USER"
        self.master.update_route()
