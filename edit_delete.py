# Run patient_manager.py to start the application.
import customtkinter as ctk
from tkinter import messagebox
import shared as ui


def select_patient(event):
    selected = ui.table.selection()
    if len(selected) > 1:
        ui.form_title.configure(text="Multiple selected")
        ui.feedback.configure(text="Select one row to edit, or delete the selected rows.")
        return
    if len(selected) == 0:
        ui.form_title.configure(text="New patient")
        return

    for patient in ui.patients:
        if patient["ID"] == selected[0]:
            for field in ui.fields:
                if field == "Gender" or field == "Status":
                    ui.inputs[field].set(patient[field])
                else:
                    ui.inputs[field].delete(0, "end")
                    ui.inputs[field].insert(0, str(patient[field]))
            ui.form_title.configure(text="Edit patient")
            ui.feedback.configure(text="Change the details or status, then click Update.")
            return

def update_patient():
    selected = ui.table.selection()
    if len(selected) != 1:
        messagebox.showwarning("Update", "Select exactly one patient to edit.")
        return
    ui.save_form(selected[0])


def delete_patients():
    selected = ui.table.selection()
    if len(selected) == 0:
        messagebox.showwarning("Delete", "Select at least one patient.")
        return
    question = "Delete " + str(len(selected)) + " selected records?"
    if len(selected) == 1:
        question = "Delete patient " + selected[0] + "?"
    if messagebox.askyesno("Confirm deletion", question):
        remaining = []
        for patient in ui.patients:
            if patient["ID"] not in selected:
                remaining.append(patient)
        ui.commit_changes(remaining, "Records deleted successfully.")

ctk.CTkButton(ui.form, text="Update", command=update_patient).grid(row=9, column=1, sticky="ew", padx=8)

ctk.CTkButton(ui.panel, text="Delete selected", command=delete_patients, width=120,
              fg_color="#B43749", hover_color="#912436").grid(row=0, column=2, padx=12)

ui.table.bind("<<TreeviewSelect>>", select_patient)
