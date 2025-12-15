import customtkinter as ctk
from tkinter import messagebox
from googletrans import Translator  # pip install googletrans==4.0.0-rc1

class TranslatePopup(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Translator")
        self.geometry("1000x600")
        self.minsize(900, 550)
        self.configure(fg_color="#FFF0F6")
        self.translator = Translator()
        self.master = master

        # ---------- LIMBI DISPONIBILE ----------
        self.languages = {
            "English": "en",
            "Romanian": "ro",
            "French": "fr",
            "Spanish": "es"
        }

        # ---------- FRAME PRINCIPAL ----------
        self.frame = ctk.CTkFrame(self, fg_color="#FFF0F6")
        self.frame.pack(expand=True, fill="both", padx=20, pady=10)

        # ---------- LIMBA SURSA ----------
        self.label_source = ctk.CTkLabel(
            self.frame, text="From", font=("Arial", 26, "bold"), text_color="#D65A92"
        )
        self.label_source.grid(row=0, column=0, padx=20, pady=(15,5))

        self.source_lang = ctk.CTkComboBox(
            self.frame,
            values=list(self.languages.keys()),
            width=250,                 # mai lat
            height=50,                 # mai înalt
            font=("Arial", 20, "bold"), # text mai mare
            fg_color="#FFD1E6",          
            dropdown_fg_color="#FFD1E6", 
            dropdown_hover_color="#FFC0DD"
        )
        self.source_lang.set("English")
        self.source_lang.grid(row=1, column=0, padx=20, pady=(0,15))

        # ---------- LIMBA TINTA ----------
        self.label_target = ctk.CTkLabel(
            self.frame, text="To", font=("Arial", 26, "bold"), text_color="#D65A92"
        )
        self.label_target.grid(row=0, column=1, padx=20, pady=(15,5))

        self.target_lang = ctk.CTkComboBox(
            self.frame,
            values=list(self.languages.keys()),
            width=250,                  # mai lat
            height=50,                  # mai înalt
            font=("Arial", 20, "bold"), # text mai mare
            fg_color="#FFD1E6",          
            dropdown_fg_color="#FFD1E6", 
            dropdown_hover_color="#FFC0DD"
        )
        self.target_lang.set("Romanian")
        self.target_lang.grid(row=1, column=1, padx=20, pady=(0,15))

        # ---------- FRAME PENTRU CASETE CU BORDURA ROZ ----------
        self.input_frame = ctk.CTkFrame(self.frame, fg_color="#FFD1E6", corner_radius=12, border_width=2, border_color="#D65A92")
        self.input_frame.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")

        self.output_frame = ctk.CTkFrame(self.frame, fg_color="#FFD1E6", corner_radius=12, border_width=2, border_color="#D65A92")
        self.output_frame.grid(row=2, column=1, padx=20, pady=10, sticky="nsew")

        # ---------- GRID CONFIG PENTRU EXPAND ----------
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)
        self.frame.grid_rowconfigure(2, weight=1)

        # ---------- TEXTBOX ORIGINAL ----------
        self.input_text = ctk.CTkTextbox(self.input_frame, font=("Arial", 22))
        self.input_text.pack(expand=True, fill="both", padx=15, pady=15)

        # ---------- TEXTBOX TRADUS ----------
        self.output_text = ctk.CTkTextbox(self.output_frame, font=("Arial", 22), state="disabled")
        self.output_text.pack(expand=True, fill="both", padx=15, pady=15)

        # ---------- FRAME PENTRU BUTOANE ----------
        self.button_frame = ctk.CTkFrame(self, fg_color="#FFF0F6")
        self.button_frame.pack(pady=20)

        # ---------- BUTON TRANSLATE ----------
        self.btn_translate = ctk.CTkButton(
            self.button_frame,
            text="Translate",
            width=250,
            height=60,
            font=("Arial", 20, "bold"),
            fg_color="#D65A92",
            hover_color="#C04C85",
            corner_radius=30,
            command=self.translate_text
        )
        self.btn_translate.pack(side="left", padx=(0, 20))

        # ---------- BUTON GO BACK ----------
        self.btn_go_back = ctk.CTkButton(
            self.button_frame,
            text="← Go Back",
            width=180,
            height=60,
            font=("Arial", 20, "bold"),
            fg_color="transparent",
            border_width=2,
            border_color="#D65A92",
            text_color="#D65A92",
            hover_color="#FFD1E6",
            corner_radius=30,
            command=self.destroy
        )
        self.btn_go_back.pack(side="left")

    def translate_text(self):
        text = self.input_text.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter some text to translate!")
            return

        src = self.languages[self.source_lang.get()]
        dest = self.languages[self.target_lang.get()]

        try:
            translated = self.translator.translate(text, src=src, dest=dest)
            self.output_text.configure(state="normal")
            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", translated.text)
            self.output_text.configure(state="disabled")
        except Exception as e:
            messagebox.showerror("Error", f"Translation failed:\n{e}")


if __name__ == "__main__":
    app = ctk.CTk()
    popup = TranslatePopup(app)
    app.mainloop()
