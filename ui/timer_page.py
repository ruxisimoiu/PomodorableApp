import customtkinter as ctk

class TimerPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#FFE6F2")
        self.master = master

        # ---------- FOCUS PRESETS ----------
        self.focus_presets = {
            "Work": [25, 0],
            "School": [45, 0],
            "Study": [60, 0],
            "Relax": [15, 0],
            "Custom": [0, 0]
        }
        self.selected_focus = "Work"

        # ---------- STARE TIMER ----------
        self.is_running = False
        self.work_minutes, self.work_seconds = self.focus_presets[self.selected_focus]
        self.time_left = self.work_minutes * 60 + self.work_seconds
        self.timer_id = None

        # ---------- CARD PRINCIPAL ----------
        self.timer_box = ctk.CTkFrame(self, fg_color="#FFD1E6", corner_radius=50)
        self.timer_box.place(relx=0.5, rely=0.5, anchor=ctk.CENTER, relwidth=0.8, relheight=0.8)
        self.timer_box.pack_propagate(False)

        # ---------- TITLU ----------
        self.label_title = ctk.CTkLabel(
            self.timer_box,
            text=" Pomodoro Timer",
            font=("Arial", 60, "bold"),
            text_color="#D65A92"
        )
        self.label_title.pack(pady=(40, 40))

        # ---------- FOCUS SELECT ----------
        self.focus_frame = ctk.CTkFrame(self.timer_box, fg_color="transparent")
        self.focus_frame.pack(pady=(0, 30))

        self.focus_var = ctk.StringVar(value="Work")
        self.focus_buttons = {}
        for focus in self.focus_presets.keys():
            btn = ctk.CTkRadioButton(
                self.focus_frame,
                text=focus,
                value=focus,
                variable=self.focus_var,
                font=("Arial", 22, "bold"),
                fg_color="#D65A92",
                text_color="#555555",
                command=self.on_focus_change
            )
            btn.pack(side="left", padx=15)
            self.focus_buttons[focus] = btn

        # ---------- TIME PICKER ----------
        self.time_picker = ctk.CTkFrame(self.timer_box, fg_color="transparent")
        self.time_picker.pack(pady=(10, 20))

        self.min_frame = self._create_time_unit("min")
        self.label_colon = ctk.CTkLabel(
            self.time_picker, text=":", font=("Arial", 200, "bold"), text_color="#D65A92"
        )
        self.label_colon.pack(side="left", padx=15)
        self.sec_frame = self._create_time_unit("sec")

        # ---------- FRAME BUFFER pentru a împinge butoanele jos ----------
        self.bottom_space = ctk.CTkFrame(self.timer_box, fg_color="transparent")
        self.bottom_space.pack(expand=True, fill="both")  # ocupă spațiul dintre rotițe și butoane

        # ---------- CONTROLS (Start / Stop) ----------
        self.control_frame = ctk.CTkFrame(self.timer_box, fg_color="transparent")
        self.control_frame.pack(side="bottom", pady=(20, 20))  # lipit jos

        self.btn_start = ctk.CTkButton(
            self.control_frame,
            text="Start",
            width=260,
            height=100,
            font=("Arial", 28, "bold"),
            fg_color="#D65A92",
            hover_color="#C94A80",
            corner_radius=40,
            command=self.start_focus
        )
        self.btn_start.pack(side="left", padx=40)

        self.btn_stop = ctk.CTkButton(
            self.control_frame,
            text="Stop",
            width=260,
            height=100,
            font=("Arial", 28, "bold"),
            fg_color="#D65A92",
            hover_color="#C94A80",
            corner_radius=40,
            command=self.stop_focus
        )
        self.btn_stop.pack(side="left", padx=40)

        # ---------- GO BACK BUTTON ----------
        self.btn_back = ctk.CTkButton(
            self,
            text="← Go Back",
            width=180,
            height=50,
            font=("Arial", 20, "bold"),
            fg_color="transparent",
            border_width=2,
            border_color="#D65A92",
            text_color="#D65A92",
            hover_color="#FFD1E6",
            command=self.go_back
        )
        self.btn_back.place(relx=0.5, rely=0.98, anchor=ctk.S)

        self.update_time_labels()

    # ================= UI HELPERS =================
    def _create_time_unit(self, unit):
        frame = ctk.CTkFrame(self.time_picker, fg_color="transparent")
        frame.pack(side="left", padx=60)

        up = ctk.CTkButton(
            frame,
            text="▲",
            width=100,
            height=60,
            font=("Arial", 30, "bold"),
            fg_color="#D65A92",
            hover_color="#C94A80",
            corner_radius=30,
            command=lambda: self.change_time(unit, 1)
        )
        up.pack()

        label = ctk.CTkLabel(
            frame,
            text="00",
            font=("Arial", 200, "bold"),  # cifre mari
            text_color="#D65A92"
        )
        label.pack(pady=10)

        down = ctk.CTkButton(
            frame,
            text="▼",
            width=100,
            height=60,
            font=("Arial", 30, "bold"),
            fg_color="#D65A92",
            hover_color="#C94A80",
            corner_radius=30,
            command=lambda: self.change_time(unit, -1)
        )
        down.pack()

        if unit == "min":
            self.label_min = label
        else:
            self.label_sec = label

        return frame

    # ================= LOGIC =================
    def on_focus_change(self):
        self.selected_focus = self.focus_var.get()
        self.work_minutes, self.work_seconds = self.focus_presets[self.selected_focus]
        self.time_left = self.work_minutes * 60 + self.work_seconds
        self.update_time_labels()

    def change_time(self, unit, delta):
        if unit == "min":
            self.work_minutes = max(0, self.work_minutes + delta)
        else:
            self.work_seconds += delta
            if self.work_seconds > 59:
                self.work_seconds = 0
                self.work_minutes += 1
            elif self.work_seconds < 0:
                if self.work_minutes > 0:
                    self.work_minutes -= 1
                    self.work_seconds = 59
                else:
                    self.work_seconds = 0
        self.focus_presets[self.selected_focus] = [self.work_minutes, self.work_seconds]
        self.time_left = self.work_minutes * 60 + self.work_seconds
        self.update_time_labels()

    def update_time_labels(self):
        self.label_min.configure(text=f"{self.work_minutes:02d}")
        self.label_sec.configure(text=f"{self.work_seconds:02d}")

    # ================= START / COUNTDOWN =================
    def start_focus(self):
        # ascunde UI inițial
        self.label_title.pack_forget()
        self.focus_frame.pack_forget()
        self.time_picker.pack_forget()
        self.control_frame.pack_forget()
        self.bottom_space.pack_forget()
        self.btn_back.place_forget()

        # ---- LABEL FOCUS MARE ----
        self.label_focus_only = ctk.CTkLabel(
            self.timer_box,
            text=self.selected_focus,
            font=("Arial", 100, "bold"),
            text_color="#D65A92"
        )
        self.label_focus_only.pack(pady=(50, 20))

        # ---- TIMER URIAȘ CENTRAL ----
        self.label_timer_only = ctk.CTkLabel(
            self.timer_box,
            text=f"{self.work_minutes:02d}:{self.work_seconds:02d}",
            font=("Arial", 450, "bold"),  # cifre foarte mari
            text_color="#D65A92"
        )
        self.label_timer_only.pack(pady=(0, 20), expand=True)

        # ---- STOP BUTTON SUB TIMER ----
        self.btn_stop_only = ctk.CTkButton(
            self.timer_box,
            text="Stop",
            width=260,
            height=100,
            font=("Arial", 28, "bold"),
            fg_color="#D65A92",
            hover_color="#C94A80",
            corner_radius=40,
            command=self.stop_focus
        )
        self.btn_stop_only.pack(side="bottom", pady=30)

        self.is_running = True
        self.countdown_only()

    def countdown_only(self):
        if not self.is_running:
            return
        if self.time_left > 0:
            self.time_left -= 1
            m = self.time_left // 60
            s = self.time_left % 60
            self.label_timer_only.configure(text=f"{m:02d}:{s:02d}")
            self.timer_id = self.after(1000, self.countdown_only)
        else:
            self.is_running = False
            self.stop_focus()

    # ================= STOP =================
    def stop_focus(self):
        if self.timer_id:
            self.after_cancel(self.timer_id)
        self.is_running = False
        self.reset_timer()

    # ================= RESET =================
    def reset_timer(self):
        if self.timer_id:
            self.after_cancel(self.timer_id)
        self.is_running = False
        self.work_minutes, self.work_seconds = self.focus_presets[self.selected_focus]
        self.time_left = self.work_minutes * 60 + self.work_seconds
        self.update_time_labels()

        # distruge elementele focus-only
        for attr in ["label_timer_only", "label_focus_only", "btn_stop_only"]:
            if hasattr(self, attr):
                getattr(self, attr).destroy()

        # refacem UI-ul inițial cu timer, rotițe și Start/Stop
        self.label_title.pack(pady=(40, 40))
        self.focus_frame.pack(pady=(0, 30))
        self.time_picker.pack(pady=(10, 20))
        self.bottom_space.pack(expand=True, fill="both")  # buffer pentru spațiu
        self.control_frame.pack(side="bottom", pady=(0, 20))  # butoanele chiar jos
        self.btn_back.place(relx=0.5, rely=0.98, anchor=ctk.S)

    # ================= GO BACK =================
    def go_back(self):
        self.reset_timer()
        self.master.route = "MENU_USER"
        self.master.update_route()
