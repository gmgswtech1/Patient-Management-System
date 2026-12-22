# Run patient_manager.py to start the application.
import customtkinter as ctk
from tkinter import messagebox
import shared as ui
from tkinter import PhotoImage, Label, TclError


# Classroom login. These example credentials are visible in the source.

attempts_left = 3


def show_password():
    if show_box.get() == 1:
        password.configure(show="")
    else:
        password.configure(show="*")


def logout():
    global attempts_left
    ui.window.grid_remove()
    ui.patients = []
    ui.show_all()
    attempts_left = 3
    username.delete(0, "end")
    password.delete(0, "end")
    show_box.deselect()
    show_password()
    login_message.configure(text="Use your administrator account.")
    ui.app.minsize(820, 510)
    ui.app.geometry("920x540")
    login_page.grid(row=0, column=0, sticky="nsew")
    username.focus_set()


def login():
    global attempts_left
    name = username.get().strip()
    secret = password.get()
    if name == "" or secret == "":
        login_message.configure(text="Enter both your username and password.")
        return

    if name == "admin" and secret == "admin123":
        records = ui.load_patients()
        if records == None:
            messagebox.showerror("Cannot load records", "Check patients.json and try again.")
            return
        ui.patients = records
        password.delete(0, "end")
        login_page.grid_remove()
        ui.app.geometry("1150x670")
        ui.app.minsize(940, 570)
        ui.dashboard()
        ui.window.grid(row=0, column=0, sticky="nsew")
        ui.show_all()
    else:
        attempts_left -= 1
        password.delete(0, "end")
        if attempts_left == 0:
            messagebox.showerror("Login failed", "Three incorrect attempts. The app will close.")
            ui.app.destroy()
        else:
            login_message.configure(text="Incorrect login. Attempts left: " + str(attempts_left))
            password.focus_set()


def submit_login(event):
    login()


ui.nav_button(6, "   Log out", logout)

# The photo and sign-in panel share one frame. Keep the image beside the code.
login_page = ctk.CTkFrame(ui.app, fg_color=ui.navy, corner_radius=0)
login_page.grid_rowconfigure(0, weight=1)
login_page.grid_columnconfigure(1, weight=1)
photo_panel = ctk.CTkFrame(login_page, width=400, corner_radius=0, fg_color="#17475B")
photo_panel.grid(row=0, column=0, sticky="ns")
photo_panel.grid_propagate(False)
try:
    # Tkinter reads PNG files directly. Keep picture so it stays visible.
    picture = PhotoImage(file="clinic.png", format="png").subsample(2, 2)
    photo = Label(photo_panel, image=picture, borderwidth=0, highlightthickness=0)
    photo.place(relx=0.5, rely=0.5, anchor="center")
except TclError:
    ctk.CTkLabel(photo_panel, text="+  CareDesk", font=("Arial", 30, "bold"),
                 text_color="white").place(relx=0.5, rely=0.5, anchor="center")

sign_in = ctk.CTkFrame(login_page, fg_color=ui.navy)
sign_in.grid(row=0, column=1)
mint = "#69E3CA"
ctk.CTkLabel(sign_in, text="+  CareDesk", text_color=mint, font=("Arial", 31, "bold")).grid(
    row=0, column=0, sticky="w")
ctk.CTkLabel(sign_in, text="PATIENT MANAGEMENT SYSTEM", font=("Arial", 12, "bold"),
             text_color="#B4CDDC").grid(row=1, column=0, sticky="w", pady=(0, 25))
ctk.CTkLabel(sign_in, text="Sign in to your account", text_color="white",
             font=("Arial", 23, "bold")).grid(row=2, column=0, sticky="w", pady=(0, 14))


def login_field(title, row):
    ctk.CTkLabel(sign_in, text=title, text_color="white", font=("Arial", 14)).grid(
        row=row, column=0, sticky="w")
    entry = ctk.CTkEntry(sign_in, width=322, height=42, corner_radius=8,
                         border_width=1, border_color="#53768B", fg_color="#12354B",
                         text_color="white", font=("Arial", 15))
    entry.grid(row=row+1, column=0, pady=(0, 9))
    return entry


username = login_field("Username", 3)
password = login_field("Password", 5)
show_box = ctk.CTkCheckBox(sign_in, text="Show password", command=show_password,
                           text_color="white", checkbox_width=18, checkbox_height=18,
                           border_width=1, border_color="#B4CDDC", fg_color=ui.teal)
show_box.grid(row=7, column=0, sticky="w", pady=(4, 16))
ctk.CTkButton(sign_in, text="Sign in", command=login, height=43, fg_color=mint,
              text_color=ui.navy, font=("Arial", 16, "bold"), hover_color="#9BEFDA",
              corner_radius=10).grid(row=8, column=0, sticky="ew")
login_message = ctk.CTkLabel(sign_in, text="", text_color="#D1E3EE", wraplength=320)
login_message.grid(row=9, column=0, pady=(9, 0))
username.bind("<Return>", submit_login)
password.bind("<Return>", submit_login)
