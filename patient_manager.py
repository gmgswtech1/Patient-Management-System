# Run this file from the repository folder. Each import builds one feature.
# A partial project shows a checklist until all four contributions arrive.
missing = []
for filename in ["registration.py", "search.py", "edit_delete.py", "login.py"]:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            if file.read().strip() == "":
                missing.append(filename)
    except FileNotFoundError:
        missing.append(filename)

if missing:
    print("Waiting for these team files in the project folder:")
    for filename in missing:
        print(" -", filename)
else:
    import shared
    import registration
    import search
    import edit_delete
    import login

    login.logout()
    shared.app.mainloop()
