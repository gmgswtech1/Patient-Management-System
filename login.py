# Run patient_manager.py to start the application.
import customtkinter as ctk
from tkinter import messagebox
import shared as ui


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
    login_message.configure(text="Enter your administrator details.")
    ui.app.minsize(390, 460)
    ui.app.geometry("460x520")
    login_page.grid(row=0, column=0)
    username.focus_set()


def login():
    global attempts_left
    name = username.get().strip()
    secret = password.get()
    if name == "" or secret == "":
        login_message.configure(text="Please enter your username and password.")
        return

    if name == "admin" and secret == "admin123":
        records = ui.load_patients()
        if records == None:
            messagebox.showerror("Cannot load records", "Check patients.json and try again.")
            return
        ui.patients = records
        password.delete(0, "end")
        login_page.grid_remove()
        ui.app.geometry("1120x660")
        ui.app.minsize(850, 560)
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


ctk.CTkButton(ui.window, text="Log out", width=90, fg_color=ui.navy,
              command=logout).grid(row=0, column=1, sticky="e", padx=18)

login_page = ctk.CTkFrame(ui.app, fg_color="white", corner_radius=16)
ctk.CTkLabel(login_page, text="PATIENT MANAGEMENT", text_color=ui.teal,
             font=("Arial", 13, "bold")).grid(row=0, column=0, pady=(28, 6))
ctk.CTkLabel(login_page, text="Admin login", text_color=ui.navy,
             font=("Arial", 26, "bold")).grid(row=1, column=0, pady=(0, 14))
ctk.CTkLabel(login_page, text="Username").grid(row=2, column=0, sticky="w", padx=26)
username = ctk.CTkEntry(login_page, width=280, height=36)
username.grid(row=3, column=0, padx=26, pady=(0, 8))
ctk.CTkLabel(login_page, text="Password").grid(row=4, column=0, sticky="w", padx=26)
password = ctk.CTkEntry(login_page, width=280, height=36, show="*")
password.grid(row=5, column=0, padx=26)
show_box = ctk.CTkCheckBox(login_page, text="Show password", command=show_password)
show_box.grid(row=6, column=0, sticky="w", padx=26, pady=12)
ctk.CTkButton(login_page, text="Log in", command=login, height=38, fg_color=ui.teal,
              hover_color="#055E55").grid(row=7, column=0, sticky="ew", padx=26)
login_message = ctk.CTkLabel(login_page, text="", text_color=ui.navy, wraplength=280)
login_message.grid(row=8, column=0, pady=(8, 22))
username.bind("<Return>", submit_login)
password.bind("<Return>", submit_login)
