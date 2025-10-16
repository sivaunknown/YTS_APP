import os
import sys
import customtkinter
from seedr_backend import seedr_backend
from Main_YTS import Main_YTS


def resource_path(relative_path: str) -> str:
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


class LoginScreen(customtkinter.CTk): 
    def __init__(self):
        super().__init__()

        self.geometry("500x300")
        self.title("YTS App")
        try:
            icon_file = resource_path('icon.ico')
            if os.path.exists(icon_file):
                self.iconbitmap(icon_file)
        except Exception:
            pass

        self.label = customtkinter.CTkLabel(self, text="Login to Seedr", font=("Arial Bold", 20))
        self.label.pack(pady=20)

        self.username_entry = customtkinter.CTkEntry(self, placeholder_text="Email")
        self.username_entry.pack(pady=10, ipadx=50)

        self.password_entry = customtkinter.CTkEntry(self, placeholder_text="Password", show="*")
        self.password_entry.pack(pady=10, ipadx=50)

        self.login_button = customtkinter.CTkButton(self, text="Login", command=self.login,fg_color="green")
        self.login_button.pack(pady=20)

        self.status = customtkinter.CTkLabel(self, text="", text_color="red")
        self.status.pack()

    def login(self):
        email = self.username_entry.get()
        password = self.password_entry.get()

        if not email or not password:
            self.status.configure(text="Please enter both email and password.")
            return

        try:
            seedr_obj = seedr_backend(email,password)
            print("log : Connected..")
            yts_app = Main_YTS()
            print("log : logged in..")
            yts_app.set_seedr(seedr_obj)
            print("log : seedr passed in")
            self.withdraw()
            yts_app.run_app(self)


        except Exception as e:
            self.status.configure(text="invalid username and password, try again but don't use 'again'..")


if __name__ == "__main__":
    login = LoginScreen()
    login.mainloop()
