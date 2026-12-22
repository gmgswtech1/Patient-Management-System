# Run patient_manager.py to start the application.
import customtkinter as ctk
from tkinter import messagebox
import shared as ui


def clear_form():
    for field in ui.fields:
        if field == "Gender":
            ui.inputs[field].set("")
        elif field == "Status":
            ui.inputs[field].set("Admitted")
        else:
            ui.inputs[field].delete(0, "end")
    for selected_id in ui.table.selection():
        ui.table.selection_remove(selected_id)
    ui.editing_id = ""
    ui.form_title.configure(text="New patient")
    ui.save_button.configure(text="Add patient")
    ui.reset_button.configure(text="Clear", command=clear_form)
    ui.feedback.configure(text="")


def read_form():
    # Read one dictionary from the seven widgets.
    record = {}
    for field in ui.fields:
        value = ui.inputs[field].get().strip()
        if value == "":
            messagebox.showwarning("Missing information", "Please enter " + field + ".")
            return None
        record[field] = value

    age = record["Age"]
    if not age.isdecimal():
        messagebox.showwarning("Invalid age", "Use digits only for age.")
        return None
    try:
        record["Age"] = int(age)
    except ValueError:
        messagebox.showwarning("Invalid age", "The number is too long.")
        return None
    if record["Age"] < 1:
        messagebox.showwarning("Invalid age", "Enter a whole number greater than zero.")
        return None
    return record

def save_form(old_id):
    record = read_form()
    if record == None:
        return

    # Skip the original row when checking for duplicates during an edit.
    for patient in ui.patients:
        if patient["ID"] != old_id and patient["ID"].lower() == record["ID"].lower():
            messagebox.showwarning("Duplicate ID", "This patient ID is already in use.")
            return

    if old_id == "":
        ui.commit_changes(ui.patients + [record], "Patient registered successfully.")
    else:
        updated = []
        for patient in ui.patients:
            if patient["ID"] == old_id:
                updated.append(record)
            else:
                updated.append(patient)
        ui.commit_changes(updated, "Patient updated successfully.")


# An empty ID means this is a new record. Editing keeps the original ID.
ui.editing_id = ""


def submit_form():
    save_form(ui.editing_id)


ui.form_page = ctk.CTkFrame(ui.window, fg_color="transparent")
ui.form_page.grid_columnconfigure(0, weight=1)
ui.form_page.grid_rowconfigure(0, weight=1)
ui.form = ctk.CTkScrollableFrame(ui.form_page, width=540, fg_color="white", corner_radius=14)
ui.form.grid(row=0, column=0, sticky="ns")
ui.form.grid_columnconfigure(1, weight=1)
ui.form_title = ctk.CTkLabel(ui.form, text="New patient", font=ui.heading, text_color=ui.navy)
ui.form_title.grid(row=0, column=0, columnspan=2, sticky="w", padx=16, pady=14)
ui.inputs = {}
row = 1
for field in ui.fields:
    ctk.CTkLabel(ui.form, text=field).grid(row=row, column=0, sticky="w", padx=16)
    if field == "Gender":
        widget = ctk.CTkComboBox(ui.form, values=ui.genders, state="readonly")
    elif field == "Status":
        widget = ctk.CTkComboBox(ui.form, values=ui.statuses, state="readonly")
    else:
        widget = ctk.CTkEntry(ui.form)
    widget.grid(row=row, column=1, sticky="ew", padx=16, pady=7)
    ui.inputs[field] = widget
    row += 1

ui.reset_button = ctk.CTkButton(ui.form, text="Clear", command=clear_form, width=105,
                                height=36, fg_color="#526978")
ui.reset_button.grid(row=8, column=0, sticky="ew", padx=16, pady=16)
ui.save_button = ctk.CTkButton(ui.form, text="Add patient", command=submit_form, height=36,
                               fg_color=ui.teal, hover_color="#055E55")
ui.save_button.grid(row=8, column=1, sticky="ew", padx=16, pady=16)

ui.clear_form = clear_form
