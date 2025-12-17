import customtkinter as ctk

class MenuPage(ctk.CTkFrame):
    def __init__(self, master, username="Guest"):
        super().__init__(master, fg_color="#FFE6F2")
        
        self.master = master
        display_name = username if username != "Guest" else "Guest"

        btn_width = 300
        btn_height = 130
        btn_font = ("Arial", 20, "bold")
        btn_padx = 25
        btn_pady = 25
        btn_corner_radius = 30

        self.content_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.content_frame.pack(expand=True)

        self.title_lbl = ctk.CTkLabel(
            self.content_frame, text=f"Hello, {display_name}!", font=("Bakerie", 56, "bold"),
            text_color="#D65A92"
        )
        self.title_lbl.pack(pady=(0, 10))

        self.subtitle = ctk.CTkLabel(
            self.content_frame, text="What would you like to do today?", font=("Bakerie", 24, "italic"),
            text_color="#777777"
        )
        self.subtitle.pack(pady=(0, 30))

        self.grid_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.grid_frame.pack()

        self.btn_calendar = ctk.CTkButton(
            self.grid_frame, text="📅 Calendar", command=self.go_calendar,
            width=btn_width, height=btn_height, font=btn_font,
            fg_color="#D65A92", hover_color="#C04C85", text_color="white",
            corner_radius=btn_corner_radius
        )
        self.btn_calendar.grid(row=0, column=0, padx=btn_padx, pady=btn_pady)

        self.btn_tasks = ctk.CTkButton(
            self.grid_frame, text="📝 Tasks", command=self.go_tasks,
            width=btn_width, height=btn_height, font=btn_font,
            fg_color="#D65A92", hover_color="#C04C85", text_color="white",
            corner_radius=btn_corner_radius
        )
        self.btn_tasks.grid(row=0, column=1, padx=btn_padx, pady=btn_pady)

        self.btn_timer = ctk.CTkButton(
            self.grid_frame, text="⏱ Timer", command=self.go_timer,
            width=btn_width, height=btn_height, font=btn_font,
            fg_color="#D65A92", hover_color="#C04C85", text_color="white",
            corner_radius=btn_corner_radius
        )
        self.btn_timer.grid(row=1, column=0, padx=btn_padx, pady=btn_pady)

        self.btn_translate = ctk.CTkButton(
            self.grid_frame, text="🌐 Translator", command=self.go_translator,
            width=btn_width, height=btn_height, font=btn_font,
            fg_color="#D65A92", hover_color="#C04C85", text_color="white",
            corner_radius=btn_corner_radius
        )
        self.btn_translate.grid(row=1, column=1, padx=btn_padx, pady=btn_pady)

        self.btn_logout = ctk.CTkButton(
            self, text="Log Out", command=self.go_logout,
            width=300, height=70, font=("Bakerie", 22, "bold"),
            fg_color="transparent", border_width=2, border_color="#D65A92",
            text_color="#D65A92", hover_color="#FFD1E6",
            corner_radius=btn_corner_radius
        )
        self.btn_logout.pack(side="bottom", pady=50)

    def go_calendar(self):
        self.master.route = "CALENDAR"
        self.master.update_route()

    def go_tasks(self):
        self.master.route = "TASKS"
        self.master.update_route()

    def go_timer(self):
        self.master.route = "TIMER"
        self.master.update_route()

    def go_translator(self):
        self.master.route = "TRANSLATOR"
        self.master.update_route()

    def go_logout(self):
        self.master.route = "LOGIN"
        self.master.update_route()
