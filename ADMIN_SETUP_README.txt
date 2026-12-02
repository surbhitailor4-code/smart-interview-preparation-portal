SMART INTERVIEW PREPARATION PORTAL - ADMIN SECTION
==================================================

What was added
--------------
- Admin dashboard page
- Add / edit / delete question interface
- Admin-only navigation in the existing navbar
- Successful admin login now opens the Admin Dashboard
- Admin users are redirected away from the student dashboard
- Admin styling is isolated in static/css/admin.css and uses the existing pink theme

What was intentionally kept
---------------------------
- Existing student pages and student functionality
- Existing main stylesheet and JavaScript
- Existing question bank and database files

Database note
-------------
app.py uses: instance/portal.db
The second file "instance/portal copy.db" is not the database selected by app.py.

The uploaded active portal.db currently contains 3 accounts with the admin role.
If the project must have exactly ONE admin, decide which account should remain the admin
before changing roles. Do not delete accounts blindly.

Creating an admin account
-------------------------
Run this from the project folder:

    python create_admin.py

The script asks for a name, email and password. It creates an admin role for a new email.
It will not create a second account with an email that already exists.

IMPORTANT:
Because the active database already has admin-role accounts, check with the project owner
which account should be the single admin before using this script or demoting any account.

Run the project
---------------
    pip install -r requirements.txt
    python app.py

Then open the local Flask address shown in the terminal.
