import customtkinter as ctk

class MenuPage(ctk.CTkFrame):

    def __init__(this, master, username="Guest"):
        # AM MODIFICAT AICI: fg_color pentru fundal roz
        super().__init__(master, fg_color="#FFE6F2")
        
        #master este obiectul PomodoroApp, e parintele
        this.master = master

        display_name = username if username != "Guest" else "Guest"
        
        # AM MODIFICAT AICI: text_color roz (#D65A92)
        this.title_lbl = ctk.CTkLabel(this, text=f"Hello, {display_name}!", font=("Roboto Medium", 28), text_color="#D65A92")
        this.title_lbl.pack(pady=(50, 5))

        # Adaugam subtitlul ca in imagine
        this.subtitle = ctk.CTkLabel(this, text="What would you like to do today?", font=("Arial", 16, "italic"), text_color="#777777")
        this.subtitle.pack(pady=(0, 40))

        # Facem un container invizibil pentru a aseza butoanele in grila (2x2)
        this.grid_frame = ctk.CTkFrame(this, fg_color="transparent")
        this.grid_frame.pack()

        # AM MODIFICAT AICI: adaugat culorile roz la butoane (fg_color, hover_color)
        # Am adaugat si width/height mai mari pentru a arata ca in imagine
        
        # Randul 0, Coloana 0
        this.btn_calendar = ctk.CTkButton(this.grid_frame, text="📅 Calendar", command=this.go_calendar, 
                                          width=240, height=100, font=("Arial", 18, "bold"),
                                          fg_color="#D65A92", hover_color="#C04C85", text_color="white")
        this.btn_calendar.grid(row=0, column=0, padx=15, pady=15)

        # Randul 0, Coloana 1
        this.btn_tasks = ctk.CTkButton(this.grid_frame, text="📝 Tasks", command=this.go_tasks,
                                       width=240, height=100, font=("Arial", 18, "bold"),
                                       fg_color="#D65A92", hover_color="#C04C85", text_color="white")
        this.btn_tasks.grid(row=0, column=1, padx=15, pady=15)

        # Randul 1, Coloana 0
        this.btn_timer = ctk.CTkButton(this.grid_frame, text="⏱ Timer", command=this.go_timer,
                                       width=240, height=100, font=("Arial", 18, "bold"),
                                       fg_color="#D65A92", hover_color="#C04C85", text_color="white")
        this.btn_timer.grid(row=1, column=0, padx=15, pady=15)

        # Randul 1, Coloana 1
        this.btn_translate = ctk.CTkButton(this.grid_frame, text="🌐 Translator", command=this.go_translator,
                                           width=240, height=100, font=("Arial", 18, "bold"),
                                           fg_color="#D65A92", hover_color="#C04C85", text_color="white")
        this.btn_translate.grid(row=1, column=1, padx=15, pady=15)

        # AM MODIFICAT AICI: butonul logout facut transparent cu contur roz (stil secundar)
        this.btn_logout = ctk.CTkButton(this, text="Log Out", command=this.go_logout,
                                        width=150, height=35,
                                        fg_color="transparent", border_width=2, border_color="#D65A92", 
                                        text_color="#D65A92", hover_color="#FFD1E6")
        this.btn_logout.pack(side="bottom", pady=50)

    def go_calendar(this):
        this.master.route = "CALENDAR"
        this.master.update_route()

    def go_tasks(this):
        this.master.route = "TASKS"
        this.master.update_route()

    def go_timer(this):
        this.master.route = "TIMER"
        this.master.update_route()

    def go_translator(this):
        this.master.route = "TRANSLATOR"
        this.master.update_route()

    def go_logout(this):
        this.master.route = "LOGIN"
        this.master.update_route()