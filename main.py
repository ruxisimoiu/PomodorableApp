import customtkinter as ctk
from ui.login_page import LoginPage
from ui.menu_page import MenuPage
from ui.calendar_page import CalendarPage
from ui.tasks_page import TasksPage


ctk.set_appearance_mode("Light")

class PomodoroApp(ctk.CTk):
    def __init__(this):
        super().__init__()
        
        # creeare fereasra 
        this.title("Pomodoro")
        this.geometry("800x600")
        this.configure(fg_color="#FFF0F6")
        try: this.after(0, lambda:this.state('zoomed')) 
        except: pass

        # var user actuala(default e Guest)
        this.active_user = "Guest"

        # storage user-parola
        this.users_db = {} 

        #prima oare merge la pagina de login
        this.route = "LOGIN"

        this.update_route()

    def update_route(this):
        if this.route == "LOGIN":
            this.show_login()
        elif this.route == "MENU_GUEST":
            this.show_menu_guest()
        elif this.route == "MENU_USER": 
            this.show_menu_user()
        elif this.route == "CALENDAR":
            this.show_calendar()
        elif this.route == "TASKS":
            this.show_tasks()

    def clear_screen(this):
        #stergem widgetuile de pe ecran;
        for widget in this.winfo_children():
            widget.destroy()
    
    def show_login(this):
        #stergem ce e pe pagina curenta
        this.clear_screen()
        
        #apelam metoda din login_page
        this.current_page = LoginPage(this)
        this.current_page.pack(fill="both", expand=True)

    def show_menu_guest(this):
        this.clear_screen()

        #apelam metoda din MenuPage, pentru login as guest      
        this.current_page = MenuPage(this, username="Guest")
        this.current_page.pack(fill="both", expand=True)

    def show_menu_user(this):
        this.clear_screen()
        
        #apelam metoda din MenuPage, dar trimitem userul salvat
        this.current_page = MenuPage(this, username=this.active_user)
        this.current_page.pack(fill="both", expand=True)

    def show_calendar(this):
        this.clear_screen()
        this.current_page = CalendarPage(this)
        this.current_page.pack(fill="both", expand=True)
       
    def show_tasks(this):
        this.clear_screen()
        this.current_page = TasksPage(this)
        this.current_page.pack(fill="both", expand=True)



if __name__ == "__main__":
    app = PomodoroApp()
    app.mainloop()
    # glpat-QEHd1I78BshkfDrCx-SCJW86MQp1OjZ1Zgk.01.0z0kbt1dq