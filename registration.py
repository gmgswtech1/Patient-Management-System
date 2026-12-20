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
    ui.form_title.configure(text="New patient")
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


def add_patient():
    save_form("")

# The dictionary connects each field name to its input widget.
ui.form = ctk.CTkScrollableFrame(ui.window, width=290, fg_color="white")
ui.form.grid(row=2, column=0, sticky="nsew", padx=(18, 12), pady=(0, 16))
ui.form.grid_columnconfigure(1, weight=1)
ui.form_title = ctk.CTkLabel(ui.form, text="New patient", font=ui.heading, text_color=ui.navy)
ui.form_title.grid(row=0, column=0, columnspan=2, sticky="w", padx=10, pady=14)
ui.inputs = {}
row = 1
for field in ui.fields:
    ctk.CTkLabel(ui.form, text=field).grid(row=row, column=0, sticky="w", padx=8)
    if field == "Gender":
        widget = ctk.CTkComboBox(ui.form, values=ui.genders, state="readonly")
    elif field == "Status":
        widget = ctk.CTkComboBox(ui.form, values=ui.statuses, state="readonly")
    else:
        widget = ctk.CTkEntry(ui.form)
    widget.grid(row=row, column=1, sticky="ew", padx=8, pady=6)
    ui.inputs[field] = widget
    row += 1

ctk.CTkButton(ui.form, text="Add patient", command=add_patient, fg_color=ui.teal,
              hover_color="#055E55").grid(row=8, column=0, columnspan=2, sticky="ew", padx=8, pady=10)
ctk.CTkButton(ui.form, text="Clear", width=90, command=clear_form,
              fg_color="#53677B").grid(row=9, column=0, sticky="ew", padx=8)


# Make this function available to the other files.
ui.clear_form = clear_form

# Make this function available to the other files.
ui.save_form = save_form
