# Patient Management System
Classroom project. Use fictional records only. Demo credentials are visible in the code. Local patients.json is unencrypted and ignored by Git.

Run from this folder in a terminal with Python installed.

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

## Team test
Try a wrong password and use the visibility checkbox. Sign in. Register fictional 001 Demo One (admitted) and 002 Demo Two (discharged). Check that blank fields, age zero, text age and duplicate IDs are rejected. Search TWO, 001 and xyz. The counters must remain 2, 1, 1. Show all. Change 001 to discharged. Restart and check that both records are discharged. Ctrl-click both, cancel deletion and verify both remain. Confirm deletion and try removing a single record too. Log out and try three wrong passwords. The program should exit.

Each member should review, improve and test their own file, explain their changes in the pull request and present their part.
