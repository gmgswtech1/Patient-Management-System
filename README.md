# CareDesk(App Name)-Patient Management System

CareDesk is a Python desktop application for a five-student GUI assignment. An administrator can register patients, search records and update admission status. The dashboard shows total, admitted and discharged patients, plus the five most recent registrations.

## Group members and their ID
| NO | Name  | ID NO |
|---|---|---|
| 1 | Firaol Tola | NSR\0708\18 |
| 2 | Frezer Dinkalem | NSR\0724\18 |
| 3 | Miliyon Kebebe  | NSR\1167\18 |
| 4 | Anteneh Yeshalem | NSR\0208\18 |
| 5 | Guyo Malicha | NSR\0766\18 |

## Below text guide you how to install what requirement and check the system plus how the files works with each other.
Run from this folder in a terminal(may be git bash, powershell or vs code terminal) with Python installed.

    python -m pip install -r requirements.txt
    python patient_manager.py

Until all four feature files arrive, the launcher prints the missing filenames. Once complete, it imports the modules in dependency order and shows the login screen. Use admin and admin123.

CustomTkinter provides the main interface. Frames group the widgets, and Grid positions them. Tkinter provides the Treeview table, confirmation dialogs and PhotoImage for the clinic picture. Pillow is not required.

Each patient is a dictionary in a shared list. The ID stays a string so leading zeros are preserved. The program saves changes to `patients.json` in the current working folder and loads the records after login. A first run without this file starts with an empty list. Git ignores the local data file.

## Using CareDesk

- **Dashboard** shows counts for all patients. Double-click a recent registration to find it in the records table.
- **Register patient** opens a blank form. Complete all seven fields and click **Add patient**.
- **Patient records** lets you search by part of a name or ID. Use **Show all** to reset the search.
- **Edit** opens the selected record. Choose **Save changes** or **Cancel**.
- **Delete selected** asks for confirmation. Hold Ctrl while clicking to select multiple records.
- **Log out** returns to the sign-in screen.


## Team responsibilities

| Member | Main files | Responsibility |
| --- | --- | --- |
| 1 | `login.py` | Login, password visibility, attempt limit and logout |
| 2 | `registration.py` | Form, input validation and saving new or edited records |
| 3 | `search.py` | Search, table, summary calculations and recent registrations |
| 4 | `edit_delete.py` | Record selection, editing and confirmed deletion |
| 5 – Group leader | `patient_manager.py`, `shared.py` | Startup, navigation, shared data, JSON storage and integration |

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
