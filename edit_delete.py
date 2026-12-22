# Run patient_manager.py to start the application.
import customtkinter as ctk
from tkinter import messagebox
import shared as ui


def edit_patient():
    selected = ui.table.selection()
    if len(selected) != 1:
        messagebox.showwarning("Edit", "Select exactly one patient to edit.")
        return

    # A single click only selects a row, so Ctrl-click can select several.
    ui.editing_id = selected[0]
    for patient in ui.patients:
        if patient["ID"] == selected[0]:
            for field in ui.fields:
                if field == "Gender" or field == "Status":
                    ui.inputs[field].set(patient[field])
                else:
                    ui.inputs[field].delete(0, "end")
                    ui.inputs[field].insert(0, str(patient[field]))
            ui.form_title.configure(text="Edit patient")
            ui.save_button.configure(text="Save changes")
            ui.reset_button.configure(text="Cancel", command=ui.open_records)
            ui.show_page(ui.form_page, "Edit patient", ui.records_button)
            return


def edit_row(event):
    if ui.table.identify_row(event.y):
        edit_patient()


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

ctk.CTkButton(ui.panel, text="Edit", command=edit_patient, width=80,
              fg_color=ui.teal).grid(row=0, column=1)
ctk.CTkButton(ui.panel, text="Delete selected", command=delete_patients, width=120,
              fg_color="#B43749", hover_color="#912436").grid(row=0, column=2, padx=12)

ui.table.bind("<Double-1>", edit_row)
