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

    ui.total_label.configure(text=str(len(ui.patients)))
    ui.in_label.configure(text=str(admitted))
    ui.out_label.configure(text=str(discharged))
    refresh_dashboard()
    count = len(ui.table.get_children())
    if count == 0 and query:
        ui.feedback.configure(text="No matching patients. Try another name or ID.")
    elif count == 0:
        ui.feedback.configure(text="No patients yet. Choose Register patient.")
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

ui.panel.grid_columnconfigure(0, weight=1)
ui.panel.grid_rowconfigure(2, weight=1)
ctk.CTkLabel(ui.panel, text="Patient directory", font=ui.heading, text_color=ui.navy).grid(
    row=0, column=0, sticky="w", padx=14, pady=12)

search = ctk.CTkEntry(ui.panel, width=100, placeholder_text="Search by name or ID")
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

ui.feedback = ctk.CTkLabel(ui.panel, text="", text_color=ui.teal, wraplength=340)
ui.feedback.grid(row=3, column=0, columnspan=3, sticky="w", padx=14, pady=(0, 10))


# Make this function available to the other files.
ui.show_all = show_all

def view_all():
    show_all()
    ui.open_records()


# Reuse the existing records. The last five added appear first.
recent = ctk.CTkFrame(ui.overview, fg_color="white", corner_radius=14)
recent.grid(row=0, column=0, sticky="nsew", padx=0)
recent.grid_columnconfigure(0, weight=1)
recent.grid_rowconfigure(1, weight=1)
ctk.CTkLabel(recent, text="Recent registrations", font=ui.heading, text_color=ui.navy).grid(
    row=0, column=0, sticky="w", padx=16, pady=18)
ctk.CTkButton(recent, text="View all", width=78, fg_color="#E3F5F1", text_color=ui.teal,
              hover_color="#C7E9E1", command=view_all).grid(row=0, column=0, sticky="e", padx=15)

style.configure("Recent.Treeview", rowheight=44, font=("Arial", 11), borderwidth=0)
recent_table = ttk.Treeview(recent, columns=("ID", "Full name", "Age", "Status"),
                            show="headings", height=5, style="Recent.Treeview", selectmode="browse")
for key, width in [("ID", 74), ("Full name", 145), ("Age", 55), ("Status", 113)]:
    recent_table.heading(key, text=key, anchor="w")
    recent_table.column(key, width=width, anchor="w")
recent_table.grid(row=1, column=0, padx=15, sticky="nsew")
hint = ctk.CTkLabel(recent, text="", text_color="#526978")
hint.grid(row=2, column=0, sticky="w", padx=16, pady=10)


def open_recent(event):
    selected = recent_table.selection()
    if selected:
        ui.open_records()
        show_all()
        ui.table.selection_set(selected[0])
        ui.table.see(selected[0])


recent_table.bind("<Double-1>", open_recent)
recent_table.bind("<Return>", open_recent)


def refresh_dashboard():
    for row in recent_table.get_children():
        recent_table.delete(row)
    for patient in reversed(ui.patients[-5:]):
        values = [patient["ID"], patient["Full name"], patient["Age"], patient["Status"]]
        recent_table.insert("", "end", iid=patient["ID"], values=values)
    total = len(ui.patients)
    if total:
        hint.configure(text="Double-click a patient to open their record.")
    else:
        hint.configure(text="Choose Register patient to add your first record.")
