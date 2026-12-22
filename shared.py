# Patient Management System | Classroom demo with fictional records only
import json
import customtkinter as ctk
from tkinter import messagebox

FILE = "patients.json"
fields = ["ID", "Full name", "Age", "Gender", "Phone", "Diagnosis / notes", "Status"]
statuses = ["Admitted", "Discharged"]
genders = ["Female", "Male", "Other", "Prefer not to say"]

# All four features use this same list and the same window.
patients = []

# Registration and search supply these functions when imported.
clear_form = None
show_all = None

# File handling. The first run starts with an empty list.
def load_patients():
    try:
        with open(FILE, "r", encoding="utf-8") as file:
            records = json.load(file)
    except FileNotFoundError:
        return []
    except (OSError, ValueError):
        return None

    # Stop if the file has an unexpected format so we don't overwrite it.
    if type(records) != list:
        return None
    ids = []
    for record in records:
        if type(record) != dict:
            return None
        for field in fields:
            if field not in record:
                return None
            if field == "Age":
                if type(record[field]) != int or record[field] < 1:
                    return None
            elif type(record[field]) != str or not record[field].strip():
                return None
        if record["Status"] not in statuses or record["ID"].lower() in ids:
            return None
        ids.append(record["ID"].lower())
    return records


def save_patients(records):
    try:
        with open(FILE, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4, ensure_ascii=False)
        return True
    except OSError:
        messagebox.showerror("Save failed", "Check folder permissions and disk space.")
        return False

def commit_changes(records, message):
    global patients
    # Only replace the current list when saving succeeds.
    if save_patients(records):
        patients = records
        show_all()
        open_records()
        feedback.configure(text=message)

# Window and summary cards
ctk.set_appearance_mode("light")
# One application window holds two pages. Only one is visible at a time.
app = ctk.CTk()
app.title("Patient Management System")
app.configure(fg_color="#EDF3F7")
app.grid_columnconfigure(0, weight=1)
app.grid_rowconfigure(0, weight=1)
window = ctk.CTkFrame(app, fg_color="transparent")
# The sidebar stays in place. Pages share the space to its right.
navy = "#0B263B"
teal = "#007969"
heading = ("Arial", 19, "bold")
window.grid_columnconfigure(1, weight=1)
window.grid_rowconfigure(2, weight=1)
sidebar = ctk.CTkFrame(window, fg_color=navy, width=184, corner_radius=0)
sidebar.grid(row=0, column=0, rowspan=3, sticky="ns")
sidebar.grid_rowconfigure(5, weight=1)
ctk.CTkLabel(sidebar, text="+  CareDesk", font=("Arial", 23, "bold"),
             text_color="white").grid(row=0, column=0, pady=(23, 0))
ctk.CTkLabel(sidebar, text="PATIENT MANAGEMENT", text_color="#9CDBCE",
             font=("Arial", 10, "bold")).grid(row=1, column=0, pady=(0, 25))

page_title = ctk.CTkLabel(window, text="Dashboard", text_color=navy, font=("Arial", 26, "bold"))
page_title.grid(row=0, column=1, sticky="w", padx=22, pady=18)
ctk.CTkLabel(window, text="Administrator", text_color=teal, fg_color="#DAF3EC",
             corner_radius=16, width=126, height=32).grid(row=0, column=1, sticky="e", padx=20)

cards = ctk.CTkFrame(window, fg_color="transparent")
cards.grid(row=1, column=1, sticky="ew", padx=14, pady=(0, 16))


def make_counter(column, title, background, ink):
    cards.grid_columnconfigure(column, weight=1, uniform="cards")
    card = ctk.CTkFrame(cards, fg_color=background, corner_radius=14)
    card.grid(row=0, column=column, sticky="ew", padx=6)
    ctk.CTkLabel(card, text=title, text_color=ink, font=("Arial", 14, "bold")).grid(
        row=0, column=0, sticky="w", padx=18, pady=(9, 0))
    number = ctk.CTkLabel(card, text="0", font=("Arial", 30, "bold"), text_color=ink)
    number.grid(row=1, column=0, sticky="w", padx=18, pady=(0, 12))
    return number


total_label = make_counter(0, "Registered patients", "#DCE9FF", "#214D89")
in_label = make_counter(1, "Admitted", "#CCF1E7", "#076556")
out_label = make_counter(2, "Discharged", "#F0E5FC", "#61428C")

# The three pages use the same space beside the sidebar.
overview = ctk.CTkFrame(window, fg_color="transparent")
overview.grid_columnconfigure(0, weight=1)
overview.grid_rowconfigure(0, weight=1)


def highlight(button):
    for item in [home_button, register_button, records_button]:
        item.configure(fg_color=navy)
    button.configure(fg_color=teal)


def show_page(page, title, button):
    # Hide the other pages before placing the selected one.
    overview.grid_remove()
    panel.grid_remove()
    form_page.grid_remove()
    page.grid(row=2, column=1, sticky="nsew", padx=20, pady=(0, 18))
    page_title.configure(text=title)
    highlight(button)


def dashboard():
    show_page(overview, "Dashboard", home_button)


def open_records():
    show_page(panel, "Patient records", records_button)


def new_patient():
    clear_form()
    show_page(form_page, "Register patient", register_button)
    inputs["ID"].focus_set()


def nav_button(row, label, action):
    button = ctk.CTkButton(sidebar, text=label, command=action, width=164, height=42,
                           anchor="w", font=("Arial", 15, "bold"), fg_color=navy,
                           hover_color="#195468", corner_radius=8)
    button.grid(row=row, column=0, padx=10, pady=3)
    return button


home_button = nav_button(2, "   Dashboard", dashboard)
register_button = nav_button(3, "   Register patient", new_patient)
records_button = nav_button(4, "   Patient records", open_records)
