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
save_form = None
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
window.grid_columnconfigure(1, weight=1)
window.grid_rowconfigure(2, weight=1)
heading = ("Arial", 20, "bold")
teal = "#08796E"
navy = "#163451"

ctk.CTkLabel(window, text="Patient Management System", font=("Arial", 26, "bold"),
             text_color=navy).grid(row=0, column=0, columnspan=2, sticky="w", padx=20, pady=14)
cards = ctk.CTkFrame(window, fg_color="transparent")
cards.grid(row=1, column=0, columnspan=2, sticky="ew", padx=14, pady=(0, 12))


def make_counter(column, color):
    cards.grid_columnconfigure(column, weight=1, uniform="cards")
    label = ctk.CTkLabel(cards, text="", height=54, corner_radius=10,
                         fg_color=color, text_color="white", font=("Arial", 16, "bold"))
    label.grid(row=0, column=column, padx=5, sticky="ew")
    return label


total_label = make_counter(0, navy)
in_label = make_counter(1, teal)
out_label = make_counter(2, "#425CA1")
