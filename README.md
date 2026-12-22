# Patient Management System
Classroom project. Use fictional records only. Demo credentials are visible in the code. Local patients.json is unencrypted and ignored by Git(Which means we don't see patients.json in our github!).
# Below text guide you how to install what requirement and check the system plus how the files works with each other.
Run from this folder in a terminal(may be git bash, powershell or vs code terminal) with Python installed.

    python -m pip install -r requirements.txt
    python patient_manager.py

Until all four feature files arrive, the launcher prints the missing filenames. Once complete, it imports the modules in dependency order and shows the login screen. Use admin and admin123.

| Owner | Branch | Files in this folder |
|---|---|---|
| 5 - Lead | main | patient_manager.py, shared.py, README.md, requirements.txt, .gitignore |
| 1 | feature/login | login.py |
| 2 | feature/registration | registration.py |
| 3 | feature/search | search.py |
| 4 | feature/update-delete | edit_delete.py |

The lead owns startup, shared window, counter labels and JSON. Registration owns the form and validation for both add and update. Search owns the table, filters and counter calculations. Edit/delete owns selection, update and deletion controls. Login owns access and logout. Each file imports shared as ui to use the same data and widgets.

## Team testing by our teacher validation requirememt plus our testing.

- Check that patients cannot be registered with empty fields.
- Check that duplicate patient IDs are not allowed.
- Check that a success message appears after registration.
- Check that only positive whole numbers are accepted for age.
- Check that patients can be searched by name or ID.
- Check that a message appears when no patient is found.
- Check that patient information can be updated.
- Check that confirmation is requested before deleting single or multiple records.
- Check that patient records are saved after closing the application.
- Check that the dashboard displays the correct patient counts.
- Check that the login and logout functions work correctly.
