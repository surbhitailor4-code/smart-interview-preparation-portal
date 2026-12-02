from app import get_db
from werkzeug.security import generate_password_hash
from getpass import getpass

name = input("Admin name: ")
email = input("Admin email: ")
password = getpass("Admin password: ")

db = get_db()

existing = db.execute(
    "SELECT id FROM users WHERE email = ?", (email,)
).fetchone()

if existing:
    print("This email already exists. No changes made.")
else:
    db.execute(
        """INSERT INTO users (name, email, password_hash, role)
           VALUES (?, ?, ?, 'admin')""",
        (name, email, generate_password_hash(password))
    )
    db.commit()
    print("Admin account created successfully!")

db.close()