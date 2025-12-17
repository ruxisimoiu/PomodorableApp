import customtkinter as ctk
import sqlite3

class LoginPage(ctk.CTkFrame):
    def __init__(self, master, guest_callback=None):
        super().__init__(master, fg_color="#FFE6F2")
        self.master = master

        # Titlu aplicație
        self.label_screen = ctk.CTkLabel(self, text="Pomodorable", font=("Arial", 36, "bold"), text_color="#D65A92")
        self.label_screen.pack(pady=(60, 20))

        # Toggle Login/Register
        self.toggle_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.toggle_frame.pack(pady=10)

        self.btn_login = ctk.CTkButton(self.toggle_frame, text="Login", width=100, height=32,
                                       fg_color="#D65A92", border_width=0, text_color="white",
                                       corner_radius=20, hover_color="#C04C85", command=self.mode_login)
        self.btn_login.pack(side="left", padx=10)
        
        self.btn_register = ctk.CTkButton(self.toggle_frame, text="Register", width=100, height=32,
                                          fg_color="transparent", border_width=2, border_color="#D65A92",
                                          text_color="black", corner_radius=20, hover_color="#FFD1E6",
                                          command=self.mode_register)
        self.btn_register.pack(side="right", padx=10)

        # Welcome text
        self.welcome_back_label = ctk.CTkLabel(self, text="Welcome Back!", font=("Arial", 18, "bold"), text_color="#555555")
        self.welcome_back_label.pack(pady=(20, 10))

        # Label pentru mesaje
        self.status_label = ctk.CTkLabel(self, text="", font=("Arial", 12), text_color="red")
        self.status_label.pack(pady=(0, 5))

        # Inputs
        self.login_user = ctk.CTkEntry(self, placeholder_text="Username", width=320, height=45,
                                       fg_color="white", border_color="#D65A92", border_width=2,
                                       corner_radius=15, text_color="black", font=("Arial", 15))
        self.login_user.pack(pady=10)
        
        self.entry_pass = ctk.CTkEntry(self, placeholder_text="Password", show="*", width=320, height=45,
                                       fg_color="white", border_color="#D65A92", border_width=2,
                                       corner_radius=15, text_color="black", font=("Arial", 15))
        self.entry_pass.pack(pady=10)

        # Confirm Password (ascuns initial)
        self.entry_confirm = ctk.CTkEntry(self, placeholder_text="Confirm Password", show="*", width=320, height=45,
                                          fg_color="white", border_color="#D65A92", border_width=2,
                                          corner_radius=15, text_color="black", font=("Arial", 15))

        # Sign In / Sign Up Button
        self.btn_signin = ctk.CTkButton(self, text="Sign In", width=320, height=45, font=("Arial", 16, "bold"),
                                        fg_color="#D65A92", text_color="white", corner_radius=25, hover_color="#C04C85",
                                        command=self.perform_login)
        self.btn_signin.pack(pady=(30, 20))

        # Guest Button
        self.btn_guest = ctk.CTkButton(self, text="Continue as Guest", width=250, height=35, font=("Arial", 13),
                                       fg_color="transparent", border_width=2, border_color="#D65A92",
                                       text_color="#D65A92", corner_radius=20, hover_color="#FFD1E6",
                                       command=self.on_guest_click)
        self.btn_guest.pack(side="bottom", pady=50)

        # Încarcă userii din baza de date
        self.load_users_from_db()

    # ==================== GUEST ====================
    def on_guest_click(self):
        self.master.active_user = "Guest"
        self.master.route = "MENU_GUEST"
        self.master.update_route() 

    # ==================== TOGGLE LOGIN/REGISTER ====================
    def mode_login(self):
        self.btn_login.configure(fg_color="#D65A92", text_color="white")
        self.btn_register.configure(fg_color="transparent", text_color="black")
        self.entry_confirm.pack_forget()
        self.btn_signin.configure(text="Sign In", command=self.perform_login)
        self.welcome_back_label.configure(text="Welcome Back!")
        self.status_label.configure(text="")

    def mode_register(self):
        self.btn_login.configure(fg_color="transparent", text_color="black")
        self.btn_register.configure(fg_color="#D65A92", text_color="white")
        if not self.entry_confirm.winfo_ismapped():
            self.entry_confirm.pack(after=self.entry_pass, pady=10)
        self.btn_signin.configure(text="Create Account", command=self.perform_register)
        self.welcome_back_label.configure(text="Create Account")
        self.status_label.configure(text="")

    def perform_login(self):
        user_text = self.login_user.get()
        pass_text = self.entry_pass.get()

        if user_text in self.master.users_db:
            real_password = self.master.users_db[user_text]
            if pass_text == real_password:
                self.master.active_user = user_text
                self.master.route = "MENU_USER" 
                self.master.update_route()
            else:
                self.status_label.configure(text="Incorrect password!", text_color="red")
        else:
            self.status_label.configure(text="Account does not exist! Please sign up.", text_color="red")

    def perform_register(self):
        user_text = self.login_user.get()
        pass_text = self.entry_pass.get()
        conf_text = self.entry_confirm.get()

        if user_text == "" or pass_text == "":
            self.status_label.configure(text="Please fill in all fields!", text_color="red")
            return

        if pass_text != conf_text:
            self.status_label.configure(text="Passwords do not match!", text_color="red")
            return

        if user_text in self.master.users_db:
            self.status_label.configure(text="Username already exists!", text_color="red")
            return

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT
            )
        """)
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (user_text, pass_text))
        conn.commit()
        conn.close()

        self.master.users_db[user_text] = pass_text

        self.status_label.configure(text="Account created successfully! Redirecting...", text_color="green")
        self.after(2000, self.mode_login)

    def load_users_from_db(self):
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT
            )
        """)
        cursor.execute("SELECT username, password FROM users")
        rows = cursor.fetchall()
        for username, password in rows:
            self.master.users_db[username] = password
        conn.close()
