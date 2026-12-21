# Run patient_manager.py to start the application.
import customtkinter as ctk
from tkinter import ttk
import shared as ui


def refresh():
    # Count all patients, even while the table shows search results.
    admitted = 0
    discharged = 0
    query = search.get().strip().lower()
    for row in ui.table.get_children():
        ui.table.delete(row)

    for patient in ui.patients:
        if patient["Status"] == "Admitted":
            admitted += 1
        else:
            discharged += 1

        # An empty search string matches every record.
        if query in patient["ID"].lower() or query in patient["Full name"].lower():
            values = []
            for field in ui.fields:
                values.append(patient[field])
            # Use the string ID as the row identifier to preserve leading zeros.
            ui.table.insert("", "end", iid=patient["ID"], values=values)

    ui.total_label.configure(text="Total patients     " + str(len(ui.patients)))
    ui.in_label.configure(text="Admitted     " + str(admitted))
    ui.out_label.configure(text="Discharged     " + str(discharged))
    count = len(ui.table.get_children())
    if count == 0 and query:
        ui.feedback.configure(text="No matching patients. Try another name or ID.")
    elif count == 0:
        ui.feedback.configure(text="No patients yet. Fill in the form to add one.")
    else:
        ui.feedback.configure(text="Showing " + str(count) + " of " + str(len(ui.patients)))


def find_patients():
    ui.clear_form()
    refresh()


def show_all():
    search.delete(0, "end")
    find_patients()

# The table has its own vertical and horizontal scrollbars.
ui.panel = ctk.CTkFrame(ui.window, fg_color="white")
ui.panel.grid(row=2, column=1, sticky="nsew", padx=(0, 18), pady=(0, 16))
ui.panel.grid_columnconfigure(0, weight=1)
ui.panel.grid_rowconfigure(2, weight=1)
ctk.CTkLabel(ui.panel, text="Patient directory", font=ui.heading, text_color=ui.navy).grid(
    row=0, column=0, columnspan=2, sticky="w", padx=14, pady=12)

search = ctk.CTkEntry(ui.panel, placeholder_text="Search by name or ID")
search.grid(row=1, column=0, sticky="ew", padx=12)
ctk.CTkButton(ui.panel, text="Search", width=80, command=find_patients).grid(row=1, column=1)
ctk.CTkButton(ui.panel, text="Show all", width=120, command=show_all,
              fg_color=ui.navy).grid(row=1, column=2, padx=12)

grid_frame = ctk.CTkFrame(ui.panel, fg_color="transparent")
grid_frame.grid(row=2, column=0, columnspan=3, sticky="nsew", padx=12, pady=12)
grid_frame.grid_columnconfigure(0, weight=1)
grid_frame.grid_rowconfigure(0, weight=1)
style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", rowheight=32, background="white", foreground=ui.navy)
style.configure("Treeview.Heading", background="#DBE9F1", foreground=ui.navy, padding=6)
style.map("Treeview", background=[("selected", ui.teal)], foreground=[("selected", "white")])
ui.table = ttk.Treeview(grid_frame, columns=ui.fields, show="headings", selectmode="extended")
widths = [75, 150, 55, 90, 115, 165, 110]
for index in range(len(ui.fields)):
    field = ui.fields[index]
    ui.table.heading(field, text=field)
    ui.table.column(field, width=widths[index], minwidth=widths[index])
ui.table.grid(row=0, column=0, sticky="nsew")
vertical = ctk.CTkScrollbar(grid_frame, command=ui.table.yview)
horizontal = ctk.CTkScrollbar(grid_frame, orientation="horizontal", command=ui.table.xview)
vertical.grid(row=0, column=1, sticky="ns")
horizontal.grid(row=1, column=0, sticky="ew")
ui.table.configure(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)

ui.feedback = ctk.CTkLabel(ui.panel, text="", text_color=ui.teal, wraplength=420)
ui.feedback.grid(row=3, column=0, columnspan=3, sticky="w", padx=14, pady=(0, 10))


# Make this function available to the other files.
ui.show_all = show_all
