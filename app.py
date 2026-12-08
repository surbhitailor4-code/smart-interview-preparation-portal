from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from pathlib import Path
from functools import wraps
import random
import os


# ============================================================
# APP CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DB_FOLDER = BASE_DIR / "instance"
DB_PATH = DB_FOLDER / "portal.db"

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "local-development-key")


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_db():
    DB_FOLDER.mkdir(exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# ============================================================
# QUESTION BANK
# ============================================================

TECHNICAL_QUESTIONS = [

    # ---------------- HTML ----------------

    (
        "Technical",
        "HTML",
        "Which HTML tag is used to create a hyperlink?",
        "<link>",
        "<a>",
        "<href>",
        "<url>",
        "B",
        "The <a> tag is used to create hyperlinks.",
        "Easy"
    ),

    (
        "Technical",
        "HTML",
        "Which HTML tag is used to display an image?",
        "<image>",
        "<img>",
        "<picture>",
        "<src>",
        "B",
        "The <img> tag is used to display an image.",
        "Easy"
    ),

    (
        "Technical",
        "HTML",
        "Which attribute specifies the destination of a hyperlink?",
        "src",
        "href",
        "link",
        "url",
        "B",
        "The href attribute specifies the destination URL of a hyperlink.",
        "Easy"
    ),

    (
        "Technical",
        "HTML",
        "Which HTML element is used for the largest heading?",
        "<heading>",
        "<h6>",
        "<h1>",
        "<head>",
        "C",
        "The <h1> element represents the largest heading.",
        "Easy"
    ),

    (
        "Technical",
        "HTML",
        "Which HTML tag is used to create an unordered list?",
        "<ol>",
        "<list>",
        "<ul>",
        "<li>",
        "C",
        "The <ul> tag creates an unordered list.",
        "Easy"
    ),

    (
        "Technical",
        "HTML",
        "Which attribute is used to provide alternative text for an image?",
        "title",
        "alt",
        "text",
        "description",
        "B",
        "The alt attribute provides alternative text for an image.",
        "Easy"
    ),

    # ---------------- CSS ----------------

    (
        "Technical",
        "CSS",
        "Which CSS property is used to change text color?",
        "font-color",
        "text-color",
        "color",
        "foreground",
        "C",
        "The color property changes the color of text.",
        "Easy"
    ),

    (
        "Technical",
        "CSS",
        "Which CSS property is used to change the background color?",
        "background-color",
        "bg-color",
        "color-background",
        "background",
        "A",
        "The background-color property sets the background color.",
        "Easy"
    ),

    (
        "Technical",
        "CSS",
        "Which CSS property is used to make text bold?",
        "font-style",
        "font-weight",
        "text-bold",
        "font-bold",
        "B",
        "The font-weight property controls the thickness of text.",
        "Easy"
    ),

    (
        "Technical",
        "CSS",
        "Which CSS layout system is commonly used for one-dimensional layouts?",
        "Grid",
        "Flexbox",
        "Float",
        "Position",
        "B",
        "Flexbox is designed mainly for one-dimensional layouts.",
        "Medium"
    ),

    (
        "Technical",
        "CSS",
        "Which property is used to create space inside an element?",
        "margin",
        "padding",
        "spacing",
        "border",
        "B",
        "Padding creates space inside an element.",
        "Easy"
    ),

    (
        "Technical",
        "CSS",
        "Which CSS property is used to create rounded corners?",
        "corner-radius",
        "border-radius",
        "round-border",
        "radius",
        "B",
        "The border-radius property creates rounded corners.",
        "Easy"
    ),

    # ---------------- JAVASCRIPT ----------------

    (
        "Technical",
        "JavaScript",
        "Which keyword declares a block-scoped variable?",
        "var",
        "let",
        "define",
        "dim",
        "B",
        "The let keyword creates a block-scoped variable.",
        "Easy"
    ),

    (
        "Technical",
        "JavaScript",
        "Which keyword is used to declare a constant?",
        "constant",
        "const",
        "fixed",
        "static",
        "B",
        "The const keyword declares a variable that cannot be reassigned.",
        "Easy"
    ),

    (
        "Technical",
        "JavaScript",
        "Which method is used to print a message in the browser console?",
        "print()",
        "console.log()",
        "display()",
        "write.console()",
        "B",
        "console.log() is commonly used to print messages in the browser console.",
        "Easy"
    ),

    (
        "Technical",
        "JavaScript",
        "Which symbol is commonly used for strict equality in JavaScript?",
        "=",
        "==",
        "===",
        "!=",
        "C",
        "The === operator checks both value and type.",
        "Medium"
    ),

    (
        "Technical",
        "JavaScript",
        "Which JavaScript method converts JSON text into a JavaScript object?",
        "JSON.parse()",
        "JSON.object()",
        "JSON.convert()",
        "JSON.toObject()",
        "A",
        "JSON.parse() converts a JSON string into a JavaScript value.",
        "Medium"
    ),

    (
        "Technical",
        "JavaScript",
        "Which event occurs when a user clicks an element?",
        "onchange",
        "onclick",
        "onhover",
        "onpress",
        "B",
        "The click event occurs when the user clicks an element.",
        "Easy"
    ),

    # ---------------- PYTHON ----------------

    (
        "Technical",
        "Python",
        "Which Python data type is immutable?",
        "List",
        "Set",
        "Dictionary",
        "Tuple",
        "D",
        "A tuple is an immutable collection in Python.",
        "Easy"
    ),

    (
        "Technical",
        "Python",
        "Which symbol is used to start a comment in Python?",
        "//",
        "#",
        "/*",
        "--",
        "B",
        "The # symbol is used for a single-line comment in Python.",
        "Easy"
    ),

    (
        "Technical",
        "Python",
        "Which function is used to find the length of a list?",
        "length()",
        "count()",
        "len()",
        "size()",
        "C",
        "The len() function returns the number of items.",
        "Easy"
    ),

    (
        "Technical",
        "Python",
        "Which keyword is used to define a function in Python?",
        "function",
        "func",
        "def",
        "define",
        "C",
        "The def keyword is used to define a function.",
        "Easy"
    ),

    (
        "Technical",
        "Python",
        "Which data structure stores key-value pairs in Python?",
        "List",
        "Tuple",
        "Dictionary",
        "Set",
        "C",
        "A dictionary stores data as key-value pairs.",
        "Easy"
    ),

    (
        "Technical",
        "Python",
        "What is the output type of the expression 5 / 2 in Python?",
        "Integer",
        "Float",
        "String",
        "Boolean",
        "B",
        "The / operator performs true division and returns a float.",
        "Medium"
    ),

    # ---------------- SQL ----------------

    (
        "Technical",
        "SQL",
        "Which SQL command is used to retrieve data?",
        "GET",
        "SELECT",
        "READ",
        "FETCH",
        "B",
        "SELECT is used to retrieve data from database tables.",
        "Easy"
    ),

    (
        "Technical",
        "SQL",
        "Which SQL command is used to add new records?",
        "ADD",
        "INSERT",
        "CREATE",
        "PUT",
        "B",
        "INSERT is used to add new records to a table.",
        "Easy"
    ),

    (
        "Technical",
        "SQL",
        "Which SQL command is used to modify existing records?",
        "CHANGE",
        "MODIFY",
        "UPDATE",
        "ALTER",
        "C",
        "UPDATE modifies existing records in a table.",
        "Easy"
    ),

    (
        "Technical",
        "SQL",
        "Which SQL command is used to remove records from a table?",
        "REMOVE",
        "DELETE",
        "DROP",
        "CLEAR",
        "B",
        "DELETE removes records from a table.",
        "Easy"
    ),

    (
        "Technical",
        "SQL",
        "Which SQL clause is used to filter rows?",
        "FILTER",
        "WHERE",
        "HAVING",
        "SELECT",
        "B",
        "The WHERE clause filters rows based on a condition.",
        "Easy"
    ),

    (
        "Technical",
        "SQL",
        "Which key uniquely identifies a record in a table?",
        "Foreign Key",
        "Primary Key",
        "Candidate Value",
        "Unique Row",
        "B",
        "A primary key uniquely identifies each record.",
        "Easy"
    ),

    # ---------------- COMPUTER BASICS / WEB ----------------

    (
        "Technical",
        "Computer Basics",
        "What does CPU stand for?",
        "Central Processing Unit",
        "Computer Personal Unit",
        "Central Program Utility",
        "Control Processing User",
        "A",
        "CPU stands for Central Processing Unit.",
        "Easy"
    ),

    (
        "Technical",
        "Computer Basics",
        "Which component is mainly used for temporary data storage while programs are running?",
        "Hard Disk",
        "RAM",
        "ROM",
        "SSD",
        "B",
        "RAM temporarily stores data used by running programs.",
        "Easy"
    ),

    (
        "Technical",
        "Computer Networks",
        "What does DNS primarily do?",
        "Encrypt files",
        "Translate domain names into IP addresses",
        "Store passwords",
        "Create websites",
        "B",
        "DNS translates domain names into IP addresses.",
        "Medium"
    ),

    (
        "Technical",
        "Web Development",
        "What does HTTP status code 404 generally indicate?",
        "Server started",
        "Unauthorized access",
        "Resource not found",
        "Successful request",
        "C",
        "HTTP 404 generally means that the requested resource was not found.",
        "Easy"
    ),

    (
        "Technical",
        "Cloud Computing",
        "Which of the following is an example of cloud storage?",
        "Google Drive",
        "Calculator",
        "Notepad",
        "Keyboard",
        "A",
        "Google Drive provides cloud-based file storage.",
        "Easy"
    ),

    (
        "Technical",
        "Web Development",
        "What is the main purpose of a backend in a web application?",
        "Only change text color",
        "Handle server-side logic and data",
        "Create keyboard shortcuts",
        "Increase screen brightness",
        "B",
        "The backend handles server-side logic, processing and data operations.",
        "Medium"
    )
]


APTITUDE_QUESTIONS = [

    # ---------------- QUANTITATIVE ----------------

    (
        "Aptitude",
        "Quantitative",
        "If 20% of a number is 50, what is the number?",
        "200",
        "250",
        "300",
        "150",
        "B",
        "50 divided by 20% gives 250.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "A product costs ₹500. After a 10% discount, what is the price?",
        "₹450",
        "₹480",
        "₹490",
        "₹400",
        "A",
        "10% of ₹500 is ₹50, so the final price is ₹450.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "What is 25% of 200?",
        "25",
        "40",
        "50",
        "75",
        "C",
        "25% of 200 is 50.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "A number is increased from 100 to 120. What is the percentage increase?",
        "10%",
        "15%",
        "20%",
        "25%",
        "C",
        "The increase is 20 out of 100, which is 20%.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "What is the average of 10, 20 and 30?",
        "15",
        "20",
        "25",
        "30",
        "B",
        "The sum is 60 and 60 divided by 3 is 20.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "If a shirt costs ₹800 and is sold at a 25% discount, what is the selling price?",
        "₹500",
        "₹550",
        "₹600",
        "₹650",
        "C",
        "25% of ₹800 is ₹200, so the selling price is ₹600.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "What is the simple interest on ₹1000 at 10% per year for 2 years?",
        "₹100",
        "₹150",
        "₹200",
        "₹250",
        "C",
        "Simple interest = P × R × T / 100 = ₹200.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "If 5 pens cost ₹100, what is the cost of 8 pens?",
        "₹120",
        "₹140",
        "₹160",
        "₹180",
        "C",
        "One pen costs ₹20, so 8 pens cost ₹160.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "A car travels 60 km in 1 hour. How far will it travel in 3 hours at the same speed?",
        "120 km",
        "150 km",
        "180 km",
        "200 km",
        "C",
        "Distance = speed × time = 60 × 3 = 180 km.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "If a number is divided by 5 and the result is 12, what is the number?",
        "50",
        "55",
        "60",
        "65",
        "C",
        "The number is 12 × 5 = 60.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "What is the ratio of 20 to 30 in simplest form?",
        "1:2",
        "2:3",
        "3:2",
        "2:5",
        "B",
        "20:30 can be simplified by dividing both numbers by 10.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "If a worker earns ₹500 per day, how much will the worker earn in 6 days?",
        "₹2500",
        "₹2800",
        "₹3000",
        "₹3500",
        "C",
        "₹500 × 6 = ₹3000.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "What is 15% of 400?",
        "40",
        "50",
        "60",
        "70",
        "C",
        "15% of 400 is 60.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "A shopkeeper buys an item for ₹400 and sells it for ₹500. What is the profit?",
        "₹50",
        "₹75",
        "₹100",
        "₹125",
        "C",
        "Profit = Selling Price − Cost Price = ₹100.",
        "Easy"
    ),

    (
        "Aptitude",
        "Quantitative",
        "If the cost price is ₹500 and selling price is ₹450, what is the loss?",
        "₹25",
        "₹50",
        "₹75",
        "₹100",
        "B",
        "Loss = Cost Price − Selling Price = ₹50.",
        "Easy"
    ),

    # ---------------- LOGICAL REASONING ----------------

    (
        "Aptitude",
        "Logical Reasoning",
        "Find the next number: 2, 4, 8, 16, ?",
        "20",
        "24",
        "32",
        "36",
        "C",
        "Each number is multiplied by 2.",
        "Easy"
    ),

    (
        "Aptitude",
        "Logical Reasoning",
        "Find the next number: 5, 10, 15, 20, ?",
        "22",
        "25",
        "30",
        "35",
        "B",
        "Each number increases by 5.",
        "Easy"
    ),

    (
        "Aptitude",
        "Logical Reasoning",
        "Find the next number: 3, 6, 9, 12, ?",
        "14",
        "15",
        "16",
        "18",
        "B",
        "Each number increases by 3.",
        "Easy"
    ),

    (
        "Aptitude",
        "Logical Reasoning",
        "Find the odd one out.",
        "Apple",
        "Mango",
        "Carrot",
        "Banana",
        "C",
        "Carrot is a vegetable while the others are fruits.",
        "Easy"
    ),

    (
        "Aptitude",
        "Logical Reasoning",
        "If CAT is coded as DBU, how is DOG coded using the same pattern?",
        "EPH",
        "EOG",
        "DPH",
        "FPI",
        "A",
        "Each letter is shifted one position forward.",
        "Medium"
    ),

    (
        "Aptitude",
        "Logical Reasoning",
        "Find the missing number: 4, 8, 12, 16, ?",
        "18",
        "20",
        "22",
        "24",
        "B",
        "Each number increases by 4.",
        "Easy"
    ),

    (
        "Aptitude",
        "Logical Reasoning",
        "If all roses are flowers and some flowers are red, which statement is definitely true?",
        "All roses are red",
        "All flowers are roses",
        "Roses are flowers",
        "No roses are red",
        "C",
        "The first statement directly establishes that roses are flowers.",
        "Medium"
    ),

    (
        "Aptitude",
        "Logical Reasoning",
        "Find the next number: 1, 4, 9, 16, ?",
        "20",
        "24",
        "25",
        "30",
        "C",
        "The numbers are squares: 1², 2², 3², 4², 5².",
        "Medium"
    ),

    (
        "Aptitude",
        "Logical Reasoning",
        "Find the odd one out.",
        "Square",
        "Triangle",
        "Circle",
        "Table",
        "D",
        "Table is not a geometric shape.",
        "Easy"
    ),

    (
        "Aptitude",
        "Logical Reasoning",
        "If Monday is the first day, what day is the fourth day?",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "C",
        "Monday, Tuesday, Wednesday, Thursday.",
        "Easy"
    ),

    # ---------------- VERBAL ----------------

    (
        "Aptitude",
        "Verbal Ability",
        "Choose the synonym of Rapid.",
        "Slow",
        "Fast",
        "Weak",
        "Late",
        "B",
        "Rapid means fast or quick.",
        "Easy"
    ),

    (
        "Aptitude",
        "Verbal Ability",
        "Choose the antonym of Hot.",
        "Warm",
        "Cold",
        "Heat",
        "Dry",
        "B",
        "The opposite of hot is cold.",
        "Easy"
    ),

    (
        "Aptitude",
        "Verbal Ability",
        "Choose the synonym of Begin.",
        "End",
        "Start",
        "Stop",
        "Close",
        "B",
        "Begin means start.",
        "Easy"
    ),

    (
        "Aptitude",
        "Verbal Ability",
        "Choose the antonym of Difficult.",
        "Hard",
        "Complex",
        "Easy",
        "Tough",
        "C",
        "The opposite of difficult is easy.",
        "Easy"
    ),

    (
        "Aptitude",
        "Verbal Ability",
        "Choose the correctly spelled word.",
        "Succesful",
        "Successful",
        "Sucessfull",
        "Successfull",
        "B",
        "Successful is the correct spelling.",
        "Easy"
    ),

    (
        "Aptitude",
        "Verbal Ability",
        "Choose the synonym of Intelligent.",
        "Clever",
        "Weak",
        "Slow",
        "Lazy",
        "A",
        "Clever is a synonym of intelligent.",
        "Easy"
    ),

    (
        "Aptitude",
        "Verbal Ability",
        "Choose the antonym of Accept.",
        "Receive",
        "Agree",
        "Reject",
        "Allow",
        "C",
        "Reject is an antonym of accept.",
        "Easy"
    ),

    (
        "Aptitude",
        "Verbal Ability",
        "Fill in the blank: She ___ to college every day.",
        "go",
        "goes",
        "going",
        "gone",
        "B",
        "She is singular, so the correct verb is goes.",
        "Easy"
    ),

    (
        "Aptitude",
        "Verbal Ability",
        "Choose the synonym of Difficult.",
        "Easy",
        "Hard",
        "Simple",
        "Clear",
        "B",
        "Hard can mean difficult.",
        "Easy"
    ),

    (
        "Aptitude",
        "Verbal Ability",
        "Choose the correctly spelled word.",
        "Environment",
        "Enviroment",
        "Envirnment",
        "Enviornment",
        "A",
        "Environment is the correct spelling.",
        "Easy"
    )
]


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

def init_db():

    connection = get_db()

    connection.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'student',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            topic TEXT NOT NULL,
            question TEXT NOT NULL,
            option_a TEXT,
            option_b TEXT,
            option_c TEXT,
            option_d TEXT,
            correct_option TEXT,
            explanation TEXT,
            difficulty TEXT DEFAULT 'Easy'
        );

        CREATE TABLE IF NOT EXISTS quiz_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            category TEXT NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            attempted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id)
                REFERENCES users(id)
                ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS quiz_attempt_questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            attempt_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            category TEXT NOT NULL,

            FOREIGN KEY (user_id)
                REFERENCES users(id)
                ON DELETE CASCADE,

            FOREIGN KEY (attempt_id)
                REFERENCES quiz_attempts(id)
                ON DELETE CASCADE,

            FOREIGN KEY (question_id)
                REFERENCES questions(id)
                ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS mock_answers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            question TEXT NOT NULL,
            answer TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (user_id)
                REFERENCES users(id)
                ON DELETE CASCADE
        );

        CREATE INDEX IF NOT EXISTS idx_quiz_attempt_questions_user
        ON quiz_attempt_questions(user_id, category);

        CREATE INDEX IF NOT EXISTS idx_quiz_attempts_user
        ON quiz_attempts(user_id, category);
    """)

    # --------------------------------------------------------
    # ADD QUESTION BANK WITHOUT DELETING OLD QUESTIONS
    # --------------------------------------------------------

    all_questions = TECHNICAL_QUESTIONS + APTITUDE_QUESTIONS

    for question_data in all_questions:

        existing = connection.execute(
            """
            SELECT id
            FROM questions
            WHERE question = ?
            """,
            (question_data[2],)
        ).fetchone()

        if not existing:

            connection.execute(
                """
                INSERT INTO questions
                (
                    category,
                    topic,
                    question,
                    option_a,
                    option_b,
                    option_c,
                    option_d,
                    correct_option,
                    explanation,
                    difficulty
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                question_data
            )

    # --------------------------------------------------------
    # UPDATE OLD MOCK ANSWERS TABLE
    # --------------------------------------------------------
    # Older versions of the project created mock_answers with
    # only user_id, question and answer. Add the new columns
    # without deleting the existing database.

    existing_columns = {
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(mock_answers)"
        ).fetchall()
    }

    if "interview_type" not in existing_columns:
        connection.execute(
            """
            ALTER TABLE mock_answers
            ADD COLUMN interview_type TEXT
            """
        )

    if "score" not in existing_columns:
        connection.execute(
            """
            ALTER TABLE mock_answers
            ADD COLUMN score INTEGER DEFAULT 0
            """
        )

    connection.commit()
    connection.close()

init_db()
# ============================================================
# GLOBAL USER DATA
# ============================================================

@app.context_processor
def inject_user():

    return {
        "current_user": session.get("user")
    }


# ============================================================
# LOGIN REQUIRED
# ============================================================

def login_required():
    if "user" not in session:
        flash("Please login to continue.", "error")
        return redirect(url_for("login"))

    return None
# ============================================================
# ADMIN ACCESS CONTROL
# ============================================================

def admin_required():
    def decorator(view_function):
        @wraps(view_function)
        def wrapped_view(*args, **kwargs):

            if "user" not in session:
                flash("Please login to continue.", "error")
                return redirect(url_for("login"))

            if session["user"].get("role") != "admin":
                flash("Access denied. Admin permission required.", "error")
                return redirect(url_for("dashboard"))

            return view_function(*args, **kwargs)

        return wrapped_view
    return decorator
    if "user" not in session:

        flash(
            "Please login to continue.",
            "error"
        )

        return redirect(
            url_for("login")
        )

    return None


# ============================================================
# HOME
# ============================================================

@app.route("/", endpoint="home")
def index():
    return render_template("index.html")


# ============================================================
# REGISTER
# ============================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        if not name or not email or not password:

            flash(
                "Please fill in all required fields.",
                "error"
            )

            return render_template(
                "register.html"
            )

        if password != confirm_password:

            flash(
                "Passwords do not match.",
                "error"
            )

            return render_template(
                "register.html"
            )

        if len(password) < 6:

            flash(
                "Password must contain at least 6 characters.",
                "error"
            )

            return render_template(
                "register.html"
            )

        connection = get_db()

        try:

            connection.execute(
                """
                INSERT INTO users
                (
                    name,
                    email,
                    password_hash
                )
                VALUES (?, ?, ?)
                """,
                (
                    name,
                    email,
                    generate_password_hash(password)
                )
            )

            connection.commit()

            flash(
                "Registration successful. Please login.",
                "success"
            )

            return redirect(
                url_for("login")
            )

        except sqlite3.IntegrityError:

            flash(
                "An account with this email already exists.",
                "error"
            )

        finally:

            connection.close()

    return render_template(
        "register.html"
    )



@app.route("/temporary-admin-setup", methods=["GET", "POST"])
def temporary_admin_setup():
    import secrets

    if request.method == "POST":
        token = request.form.get("token", "")
        email = request.form.get("email", "").strip().lower()

        correct_token = os.environ.get("ADMIN_SETUP_TOKEN", "")

        if not correct_token or not secrets.compare_digest(token, correct_token):
            return "Invalid setup token", 403

        connection = get_db()

        user = connection.execute(
            "SELECT id FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        if not user:
            connection.close()
            return "Account not found. Register on the live website first."

        connection.execute(
            "UPDATE users SET role = 'admin' WHERE email = ?",
            (email,)
        )
        connection.commit()
        connection.close()

        return "Admin role updated. Please remove this temporary route."

    return """
    <form method="POST">
        <input name="email" type="email" placeholder="Your registered email" required>
        <input name="token" type="password" placeholder="Setup token" required>
        <button type="submit">Make Admin</button>
    </form>
    """


# ============================================================
# LOGIN
# ============================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        connection = get_db()

        user = connection.execute(
            """
            SELECT *
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        connection.close()

        if user and check_password_hash(
            user["password_hash"],
            password
        ):

            session.clear()

            session["user"] = {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"],
                "role": user["role"]
            }

            if user["role"] == "admin":
                return redirect(url_for("admin_dashboard"))

            return redirect(url_for("dashboard"))

        flash(
            "Invalid email or password.",
            "error"
        )

    return render_template(
        "login.html"
    )


# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():

    session.clear()

    flash(
        "You have been logged out.",
        "success"
    )

    return redirect(url_for("login"))


# ============================================================
# DASHBOARD
# ============================================================

@app.route("/dashboard")
def dashboard():

    guard = login_required()

    if guard:
        return guard

    if session["user"].get("role") == "admin":
        return redirect(url_for("admin_dashboard"))

    user_id = session["user"]["id"]

    connection = get_db()

    stats = connection.execute(
        """
        SELECT
            COUNT(*) AS attempts,
            COALESCE(MAX(score), 0) AS best_score,
            COALESCE(SUM(score), 0) AS total_score,
            COALESCE(SUM(total), 0) AS total_questions
        FROM quiz_attempts
        WHERE user_id = ?
        """,
        (user_id,)
    ).fetchone()

    recent = connection.execute(
        """
        SELECT
            category,
            score,
            total,
            attempted_at
        FROM quiz_attempts
        WHERE user_id = ?
        ORDER BY attempted_at DESC
        LIMIT 5
        """,
        (user_id,)
    ).fetchall()

    connection.close()

    return render_template(
        "dashboard.html",
        stats=stats,
        recent=recent
    )


# ============================================================
# ADMIN DASHBOARD AND QUESTION MANAGEMENT
# ============================================================

@app.route("/admin")
@admin_required()
def admin_dashboard():
    connection = get_db()

    total_questions = connection.execute(
        "SELECT COUNT(*) FROM questions"
    ).fetchone()[0]

    total_students = connection.execute(
        "SELECT COUNT(*) FROM users WHERE role = 'student'"
    ).fetchone()[0]

    questions = connection.execute(
        "SELECT * FROM questions ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return render_template(
        "admin_dashboard.html",
        total_questions=total_questions,
        total_students=total_students,
        questions=questions
    )


@app.route("/admin/add-question", methods=["POST"])
@admin_required()
def add_question():
    category = request.form.get("category", "").strip()
    topic = request.form.get("topic", "").strip()
    question = request.form.get("question", "").strip()
    option_a = request.form.get("option_a", "").strip()
    option_b = request.form.get("option_b", "").strip()
    option_c = request.form.get("option_c", "").strip()
    option_d = request.form.get("option_d", "").strip()
    correct_option = request.form.get("correct_option", "").strip()
    explanation = request.form.get("explanation", "").strip()
    difficulty = request.form.get("difficulty", "").strip()

    if not all([
        category, topic, question,
        option_a, option_b, option_c, option_d,
        correct_option, explanation, difficulty
    ]):
        flash("Please fill in all question fields.", "error")
        return redirect(url_for("admin_dashboard"))

    if category not in ["Technical", "Aptitude"]:
        flash("Invalid question category.", "error")
        return redirect(url_for("admin_dashboard"))

    if correct_option not in ["A", "B", "C", "D"]:
        flash("Select a valid correct option.", "error")
        return redirect(url_for("admin_dashboard"))

    if difficulty not in ["Easy", "Medium", "Hard"]:
        flash("Select a valid difficulty.", "error")
        return redirect(url_for("admin_dashboard"))

    connection = get_db()

    connection.execute(
        """
        INSERT INTO questions
        (
            category, topic, question,
            option_a, option_b, option_c, option_d,
            correct_option, explanation, difficulty
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            category, topic, question,
            option_a, option_b, option_c, option_d,
            correct_option, explanation, difficulty
        )
    )

    connection.commit()
    connection.close()

    flash("Question added successfully.", "success")
    return redirect(url_for("admin_dashboard"))


@app.route("/admin/edit-question/<int:question_id>", methods=["GET", "POST"])
@admin_required()
def edit_question(question_id):
    connection = get_db()

    existing_question = connection.execute(
        "SELECT * FROM questions WHERE id = ?",
        (question_id,)
    ).fetchone()

    if not existing_question:
        connection.close()
        flash("Question not found.", "error")
        return redirect(url_for("admin_dashboard"))

    if request.method == "POST":
        category = request.form.get("category", "").strip()
        topic = request.form.get("topic", "").strip()
        question = request.form.get("question", "").strip()
        option_a = request.form.get("option_a", "").strip()
        option_b = request.form.get("option_b", "").strip()
        option_c = request.form.get("option_c", "").strip()
        option_d = request.form.get("option_d", "").strip()
        correct_option = request.form.get("correct_option", "").strip()
        explanation = request.form.get("explanation", "").strip()
        difficulty = request.form.get("difficulty", "").strip()

        if not all([
            category, topic, question,
            option_a, option_b, option_c, option_d,
            correct_option, explanation, difficulty
        ]):
            flash("Please fill in all fields.", "error")
        elif category not in ["Technical", "Aptitude"]:
            flash("Invalid category.", "error")
        elif correct_option not in ["A", "B", "C", "D"]:
            flash("Invalid correct option.", "error")
        elif difficulty not in ["Easy", "Medium", "Hard"]:
            flash("Invalid difficulty.", "error")
        else:
            connection.execute(
                """
                UPDATE questions
                SET category = ?, topic = ?, question = ?,
                    option_a = ?, option_b = ?, option_c = ?, option_d = ?,
                    correct_option = ?, explanation = ?, difficulty = ?
                WHERE id = ?
                """,
                (
                    category, topic, question,
                    option_a, option_b, option_c, option_d,
                    correct_option, explanation, difficulty,
                    question_id
                )
            )

            connection.commit()
            connection.close()

            flash("Question updated successfully.", "success")
            return redirect(url_for("admin_dashboard"))

    connection.close()

    return render_template(
        "edit_question.html",
        question=existing_question
    )


@app.route("/admin/delete-question/<int:question_id>", methods=["POST"])
@admin_required()
def delete_question(question_id):
    connection = get_db()

    existing_question = connection.execute(
        "SELECT id FROM questions WHERE id = ?",
        (question_id,)
    ).fetchone()

    if not existing_question:
        connection.close()
        flash("Question not found.", "error")
        return redirect(url_for("admin_dashboard"))

    # Preserve quiz history: do not delete a question already attempted.
    used_question = connection.execute(
        """
        SELECT id FROM quiz_attempt_questions
        WHERE question_id = ?
        LIMIT 1
        """,
        (question_id,)
    ).fetchone()

    if used_question:
        connection.close()
        flash(
            "This question is already used in quiz history and cannot be deleted.",
            "error"
        )
        return redirect(url_for("admin_dashboard"))

    connection.execute(
        "DELETE FROM questions WHERE id = ?",
        (question_id,)
    )

    connection.commit()
    connection.close()

    flash("Question deleted successfully.", "success")
    return redirect(url_for("admin_dashboard"))


# ============================================================
# GET RANDOM QUIZ QUESTIONS
# ============================================================

def get_quiz_questions(category, user_id, number_of_questions=10):

    connection = get_db()

    # First get questions that this user has NOT attempted before.
    unseen_questions = connection.execute(
        """
        SELECT *
        FROM questions
        WHERE category = ?
        AND id NOT IN (
            SELECT question_id
            FROM quiz_attempt_questions
            WHERE user_id = ?
            AND category = ?
        )
        """,
        (
            category,
            user_id,
            category
        )
    ).fetchall()

    unseen_questions = list(unseen_questions)

    # Randomize unseen questions.
    random.shuffle(unseen_questions)

    selected_questions = unseen_questions[
        :number_of_questions
    ]

    # If fewer than 10 fresh questions remain,
    # fill the remaining slots from the complete bank.
    if len(selected_questions) < number_of_questions:

        selected_ids = {
            question["id"]
            for question in selected_questions
        }

        remaining_needed = (
            number_of_questions -
            len(selected_questions)
        )

        all_questions = connection.execute(
            """
            SELECT *
            FROM questions
            WHERE category = ?
            """,
            (category,)
        ).fetchall()

        reusable_questions = [
            question
            for question in all_questions
            if question["id"] not in selected_ids
        ]

        random.shuffle(reusable_questions)

        selected_questions.extend(
            reusable_questions[:remaining_needed]
        )

    connection.close()

    return selected_questions


# ============================================================
# TECHNICAL QUIZ
# ============================================================

@app.route("/technical")
def technical():

    guard = login_required()

    if guard:
        return guard

    user_id = session["user"]["id"]

    questions = get_quiz_questions(
        "Technical",
        user_id,
        10
    )

    return render_template(
        "quiz.html",
        questions=questions,
        category="Technical",
        total=len(questions)
    )


# ============================================================
# APTITUDE QUIZ
# ============================================================

@app.route("/aptitude")
def aptitude():

    guard = login_required()

    if guard:
        return guard

    user_id = session["user"]["id"]

    questions = get_quiz_questions(
        "Aptitude",
        user_id,
        10
    )

    return render_template(
        "quiz.html",
        questions=questions,
        category="Aptitude",
        total=len(questions)
    )


# ============================================================
# SUBMIT QUIZ
# ============================================================

@app.route("/submit-quiz", methods=["POST"])
def submit_quiz():

    guard = login_required()

    if guard:
        return guard

    category = request.form.get(
        "category",
        "Quiz"
    )

    question_ids = request.form.getlist(
        "question_id"
    )

    user_id = session["user"]["id"]

    score = 0

    questions = []

    review_data = []

    connection = get_db()

    # --------------------------------------------------------
    # PROCESS EACH QUESTION
    # --------------------------------------------------------

    for question_id in question_ids:

        question = connection.execute(
            """
            SELECT *
            FROM questions
            WHERE id = ?
            """,
            (question_id,)
        ).fetchone()

        if not question:
            continue

        questions.append(question)

        selected_answer = request.form.get(
            f"answer_{question_id}",
            ""
        )

        correct_answer = question["correct_option"]

        is_correct = (
            selected_answer == correct_answer
        )

        if is_correct:
            score += 1

        # Selected answer text
        selected_text = ""

        if selected_answer == "A":
            selected_text = question["option_a"]

        elif selected_answer == "B":
            selected_text = question["option_b"]

        elif selected_answer == "C":
            selected_text = question["option_c"]

        elif selected_answer == "D":
            selected_text = question["option_d"]

        else:
            selected_text = "Not answered"

        # Correct answer text
        correct_text = ""

        if correct_answer == "A":
            correct_text = question["option_a"]

        elif correct_answer == "B":
            correct_text = question["option_b"]

        elif correct_answer == "C":
            correct_text = question["option_c"]

        elif correct_answer == "D":
            correct_text = question["option_d"]

        review_data.append(
            {
                "question": question["question"],
                "topic": question["topic"],
                "difficulty": question["difficulty"],
                "selected_answer": selected_text,
                "correct_answer": correct_text,
                "explanation": question["explanation"],
                "is_correct": is_correct
            }
        )

    total = len(questions)

    # --------------------------------------------------------
    # SAVE QUIZ ATTEMPT
    # --------------------------------------------------------

    cursor = connection.execute(
        """
        INSERT INTO quiz_attempts
        (
            user_id,
            category,
            score,
            total
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            user_id,
            category,
            score,
            total
        )
    )

    attempt_id = cursor.lastrowid

    # --------------------------------------------------------
    # SAVE QUESTIONS USED IN THIS ATTEMPT
    # --------------------------------------------------------

    for question in questions:

        connection.execute(
            """
            INSERT INTO quiz_attempt_questions
            (
                user_id,
                attempt_id,
                question_id,
                category
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                user_id,
                attempt_id,
                question["id"],
                category
            )
        )

    connection.commit()

    connection.close()

    return render_template(
        "quiz_result.html",
        category=category,
        score=score,
        total=total,
        review_data=review_data
    )


# ============================================================
# HR PREPARATION
# ============================================================

@app.route("/hr")
def hr():

    guard = login_required()
    if guard:
        return guard

    hr_categories = [{'category': 'About You', 'level': 'Basic', 'question': 'Tell me about yourself.', 'what': ['Give a concise professional introduction.'], 'structure': ['Introduction', 'Education', 'Skills', 'Project', 'Goal'], 'sample': 'I am a BCA student interested in technology and web development. I have built academic projects and developed basic skills in HTML, CSS, JavaScript and Python. I enjoy learning by solving practical problems, and I am looking for an opportunity where I can apply my skills and grow professionally.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Start with your present, then connect your background to the role.', 'id': 1}, {'category': 'About You', 'level': 'Basic', 'question': 'Walk me through your resume.', 'what': ['Explain your education, skills and projects in a logical order.'], 'structure': ['Education', 'Skills', 'Projects', 'Learning', 'Goal'], 'sample': 'I am pursuing BCA and have focused on technical subjects and practical projects. My main skills include HTML, CSS, JavaScript and Python. I have worked on web-based projects that helped me understand development and problem-solving. I am now looking to strengthen these skills through professional work.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not read every line; explain the points most relevant to the job.', 'id': 2}, {'category': 'About You', 'level': 'Basic', 'question': 'What are your greatest strengths?', 'what': ['Choose strengths that you can support with evidence.'], 'structure': ['Strength', 'Example', 'Result'], 'sample': 'One of my strengths is that I am willing to learn. When I face a new technology, I break it into smaller topics, use documentation and practice through small tasks. I am also patient while solving problems and try to understand the reason behind an issue instead of giving up quickly.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Use two or three genuine strengths instead of a long list.', 'id': 3}, {'category': 'About You', 'level': 'Basic', 'question': 'What is your biggest weakness?', 'what': ['Show self-awareness and an improvement plan.'], 'structure': ['Weakness', 'Impact', 'Action', 'Improvement'], 'sample': 'Earlier, I sometimes spent too much time trying to make a task perfect. I am improving this by setting a time limit, completing the important requirements first and then using the remaining time for refinement. This has helped me become more practical with deadlines.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not present a fake strength as a weakness or say you have no weaknesses.', 'id': 4}, {'category': 'About You', 'level': 'Basic', 'question': 'What makes you different from other candidates?', 'what': ['Explain a useful combination of qualities without comparing negatively.'], 'structure': ['Quality', 'Evidence', 'Value'], 'sample': 'I bring a combination of a technical learning mindset, practical project experience and willingness to accept feedback. I may be a fresher, but I am comfortable learning new tools, practicing regularly and improving from mistakes. I would bring a responsible and growth-oriented approach to the role.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Focus on what you can contribute rather than claiming you are better than others.', 'id': 5}, {'category': 'About You', 'level': 'Intermediate', 'question': 'How would you describe yourself in three words?', 'what': ['Choose professional qualities you can demonstrate.'], 'structure': ['Three qualities', 'Short evidence'], 'sample': 'I would describe myself as curious, responsible and persistent. I enjoy learning new technical concepts, I take my assigned work seriously, and I continue working through a problem until I understand a practical solution.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid generic words that you cannot support.', 'id': 6}, {'category': 'About You', 'level': 'Intermediate', 'question': 'What is one achievement you are proud of?', 'what': ['Choose an achievement that shows effort, learning or impact.'], 'structure': ['Situation', 'Action', 'Result', 'Learning'], 'sample': 'One achievement I am proud of is completing a practical project while learning technologies that were new to me. I had to understand the requirements, solve errors and improve the interface. It taught me that consistent practice and debugging are as important as knowing the theory.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Academic achievements and projects are valid for freshers when explained with your contribution.', 'id': 7}, {'category': 'About You', 'level': 'Intermediate', 'question': 'What have you learned from your projects?', 'what': ['Connect projects with technical and professional learning.'], 'structure': ['Project', 'Challenge', 'Action', 'Learning'], 'sample': 'My projects taught me how frontend pages connect with backend logic, how to debug errors and how small design decisions affect usability. I also learned to break a large task into smaller steps and test each part before moving ahead.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not only list features; explain what you learned by building them.', 'id': 8}, {'category': 'About You', 'level': 'Intermediate', 'question': 'What is your biggest area for improvement?', 'what': ['Identify a real skill gap and show a practical improvement plan.'], 'structure': ['Gap', 'Current action', 'Measurement'], 'sample': 'I am working on improving my programming problem-solving speed. I am practicing small logic problems regularly, writing the solution step by step and reviewing mistakes. My goal is to become more confident at converting a requirement into working code.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Choose something manageable and relevant to professional growth.', 'id': 9}, {'category': 'About You', 'level': 'Intermediate', 'question': 'How do you handle feedback about your work?', 'what': ['Show that you can listen, evaluate and act on feedback.'], 'structure': ['Listen', 'Clarify', 'Apply', 'Review'], 'sample': 'I first understand the reason behind the feedback and ask questions if something is unclear. If it improves the result, I apply it and review the updated work. I see useful feedback as a way to improve both the current task and my future approach.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not become defensive or say you accept every suggestion without thinking.', 'id': 10}, {'category': 'About You', 'level': 'Advanced', 'question': 'What is something you recently taught yourself?', 'what': ['Demonstrate independent learning.'], 'structure': ['Topic', 'Why', 'Learning method', 'Application'], 'sample': 'Recently I learned more about Flask and SQLite while building a web project. I studied the basic request flow, database operations and templates, then applied them in a small application. Building something with the concept helped me remember it better than only reading about it.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Choose a real topic and mention how you used it.', 'id': 11}, {'category': 'About You', 'level': 'Advanced', 'question': 'Tell me about a time you changed your approach after making a mistake.', 'what': ['Show reflection and adaptability.'], 'structure': ['Situation', 'Mistake', 'Change', 'Result'], 'sample': 'While working on a project, I once tried to change several parts at the same time and made debugging harder. I changed my approach by modifying one part at a time and testing after each change. This made errors easier to locate and improved my development process.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Take responsibility without overexplaining the mistake.', 'id': 12}, {'category': 'About You', 'level': 'Advanced', 'question': 'What professional quality are you trying to build now?', 'what': ['Show a specific quality connected to your next career stage.'], 'structure': ['Quality', 'Reason', 'Practice', 'Expected result'], 'sample': 'I am working on becoming more structured in problem-solving. I am practicing how to clarify a requirement, divide it into smaller tasks, test each step and document the result. I believe this will help me work more independently in a professional environment.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid vague answers such as simply saying confidence.', 'id': 13}, {'category': 'About You', 'level': 'Advanced', 'question': 'How do you decide what to learn next?', 'what': ['Explain how you prioritize learning instead of following every trend.'], 'structure': ['Goal', 'Requirement', 'Priority', 'Practice'], 'sample': 'I first consider my career goal and the skills required for the roles I am targeting. Then I prioritize one useful topic, learn the fundamentals and apply it through a small project. This prevents me from jumping between too many technologies at once.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Connect learning choices to your career direction.', 'id': 14}, {'category': 'About You', 'level': 'Advanced', 'question': 'What would you want an interviewer to remember about you?', 'what': ['End with a concise professional value statement.'], 'structure': ['Strength', 'Evidence', 'Work attitude'], 'sample': 'I would like the interviewer to remember that I am a fresher who is serious about learning, comfortable with practical work and willing to improve through feedback. I may not know everything yet, but I take responsibility for learning what the role requires.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not repeat your complete introduction.', 'id': 15}, {'category': 'Career & Goals', 'level': 'Basic', 'question': 'Why did you choose this career?', 'what': ['Explain your genuine interest and how it developed.'], 'structure': ['Interest', 'Experience', 'Direction'], 'sample': 'I chose technology because I enjoy understanding how applications work and creating useful solutions. During my studies and projects, I became more interested in development and practical problem-solving. I want to build a career where I can keep improving these skills through real work.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid saying you chose it only because it has jobs.', 'id': 16}, {'category': 'Career & Goals', 'level': 'Basic', 'question': 'Why do you want this job?', 'what': ['Connect the role with your current skills and learning goals.'], 'structure': ['Role', 'Skills', 'Learning', 'Contribution'], 'sample': 'This role matches my current technical foundation and gives me an opportunity to learn through real responsibilities. I want to apply what I have learned in projects, understand professional development practices and contribute while continuing to improve my skills.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not make salary the main reason.', 'id': 17}, {'category': 'Career & Goals', 'level': 'Basic', 'question': 'Where do you see yourself in five years?', 'what': ['Give a realistic direction rather than an exact title.'], 'structure': ['Skill growth', 'Responsibility', 'Long-term direction'], 'sample': 'In five years, I want to be a dependable technical professional who can handle projects with less supervision and contribute to important tasks. I also want to keep learning and gradually take more responsibility as my experience grows.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid unrealistic promises or saying you have no plan.', 'id': 18}, {'category': 'Career & Goals', 'level': 'Basic', 'question': 'What are your short-term career goals?', 'what': ['Describe the next practical steps in your career.'], 'structure': ['First role', 'Skills', 'Experience'], 'sample': 'My short-term goal is to start in a role where I can apply my technical foundation, learn professional workflows and gain practical experience. I want to become stronger in coding, debugging and communication while contributing to the team.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Keep goals connected to the role you are applying for.', 'id': 19}, {'category': 'Career & Goals', 'level': 'Basic', 'question': 'What are your long-term career goals?', 'what': ['Show a direction while remaining open to growth.'], 'structure': ['Foundation', 'Expertise', 'Responsibility'], 'sample': 'My long-term goal is to become a strong technical professional with practical expertise in my chosen area. I want to handle projects independently, keep learning new technologies when they are useful and eventually take responsibility for larger technical work.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not give an unrelated long-term plan.', 'id': 20}, {'category': 'Career & Goals', 'level': 'Intermediate', 'question': 'Why should your career goals matter to us?', 'what': ["Show how your goals can align with the employer's needs."], 'structure': ['Goal', 'Alignment', 'Contribution'], 'sample': 'My goals are focused on building practical technical skills and taking more responsibility over time. That aligns with an employer because I want to learn the work properly, contribute consistently and grow into someone who can handle more complex responsibilities.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not make the answer only about what the company can give you.', 'id': 21}, {'category': 'Career & Goals', 'level': 'Intermediate', 'question': 'What motivates you to perform well?', 'what': ['Identify sustainable sources of motivation.'], 'structure': ['Motivator', 'Example', 'Result'], 'sample': 'I am motivated by learning something useful and seeing measurable improvement in my work. When I solve a difficult problem or complete a project feature successfully, it encourages me to take on the next challenge and improve further.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid saying you are motivated only by money or praise.', 'id': 22}, {'category': 'Career & Goals', 'level': 'Intermediate', 'question': 'What kind of role are you looking for?', 'what': ['Describe the work environment and responsibilities you want.'], 'structure': ['Role', 'Responsibilities', 'Growth'], 'sample': 'I am looking for an entry-level technical role where I can work on practical tasks, learn from experienced teammates and gradually take more responsibility. I am open to the exact title if the work helps me build relevant skills.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid demanding a specific title without understanding the work.', 'id': 23}, {'category': 'Career & Goals', 'level': 'Intermediate', 'question': 'What would make you leave a job?', 'what': ['Show maturity about career decisions.'], 'structure': ['Professional reason', 'Communication', 'Decision'], 'sample': 'I would normally try to solve problems through communication and learning before considering a change. If there is a long-term mismatch between the role and the career direction I am building, I would evaluate it professionally rather than making a quick decision.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not criticize previous employers or focus only on salary.', 'id': 24}, {'category': 'Career & Goals', 'level': 'Intermediate', 'question': 'How do you measure career progress?', 'what': ['Use practical indicators of growth.'], 'structure': ['Skills', 'Responsibility', 'Results', 'Feedback'], 'sample': 'I measure progress by the skills I can apply independently, the complexity of work I can handle and the quality of my results. Feedback from seniors and the ability to take greater responsibility are also important indicators for me.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not measure progress only by designation.', 'id': 25}, {'category': 'Career & Goals', 'level': 'Advanced', 'question': 'How would you balance learning with delivering work?', 'what': ['Show that learning supports delivery rather than delaying it.'], 'structure': ['Requirement', 'Priority', 'Targeted learning', 'Delivery'], 'sample': 'I would first understand the immediate requirement and deadline. Then I would learn only the concepts necessary for the task, apply them in a small test if needed and move to the actual implementation. I would communicate early if a knowledge gap affects the timeline.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not use learning as an excuse for missing deadlines.', 'id': 26}, {'category': 'Career & Goals', 'level': 'Advanced', 'question': 'What would you do if your first role is not exactly what you expected?', 'what': ['Show adaptability without ignoring important career needs.'], 'structure': ['Understand', 'Adapt', 'Learn', 'Reassess'], 'sample': 'I would first understand the actual responsibilities and identify what I can learn from them. If the work provides useful skills, I would adapt and contribute. If there is a genuine long-term mismatch, I would discuss it professionally and make a considered decision.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not immediately reject unfamiliar responsibilities.', 'id': 27}, {'category': 'Career & Goals', 'level': 'Advanced', 'question': 'What skill do you want to master next and why?', 'what': ['Prioritize a skill based on career value.'], 'structure': ['Skill', 'Career relevance', 'Learning plan', 'Application'], 'sample': 'I want to strengthen my backend and cloud fundamentals because they can help me understand complete application deployment. I would learn the core concepts first and then apply them through small projects rather than trying to master everything at once.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Choose one skill and show a realistic plan.', 'id': 28}, {'category': 'Career & Goals', 'level': 'Advanced', 'question': 'How would you respond if your career path changes?', 'what': ['Show flexibility while keeping a stable learning mindset.'], 'structure': ['New information', 'Evaluate', 'Transferable skills', 'Decision'], 'sample': 'I would evaluate why the direction is changing and what skills remain transferable. I would research the new path, identify the gaps and test the work through a small project before making a major decision.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not imply that you change direction without research.', 'id': 29}, {'category': 'Career & Goals', 'level': 'Advanced', 'question': 'What does career success mean to you?', 'what': ['Define success through capability and contribution.'], 'structure': ['Capability', 'Reliability', 'Growth', 'Contribution'], 'sample': 'For me, career success means becoming capable enough to handle meaningful work reliably, continuing to learn and contributing value to the team. Recognition and compensation are important, but they should follow real skill and responsibility growth.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid defining success only through salary or title.', 'id': 30}, {'category': 'Company & Job', 'level': 'Basic', 'question': 'Why do you want to join our company?', 'what': ['Show that you understand the company and role.'], 'structure': ['Company', 'Role', 'Fit', 'Contribution'], 'sample': 'I want to join because the role matches the technical direction I am building and gives me an opportunity to work on real responsibilities. I am also interested in learning how a professional team works while contributing through my current skills and willingness to learn.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do basic research before the interview.', 'id': 31}, {'category': 'Company & Job', 'level': 'Basic', 'question': 'What do you know about our company?', 'what': ['Demonstrate basic research and relevant understanding.'], 'structure': ['Business', 'Products/Services', 'Role connection'], 'sample': 'From my research, I understand that the company works in its specific industry and provides products or services for its customers. I also noticed that this role involves responsibilities related to my current skills, which is one reason I applied.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not repeat a generic statement that could describe any company.', 'id': 32}, {'category': 'Company & Job', 'level': 'Basic', 'question': 'Why should we hire you?', 'what': ["Connect your preparation with the employer's needs."], 'structure': ['Skills', 'Evidence', 'Attitude', 'Value'], 'sample': 'You can consider me because I have a relevant academic foundation, practical project experience and a willingness to learn. I take feedback seriously and can contribute to entry-level tasks while continuously improving my technical and professional skills.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not claim to be the best candidate without evidence.', 'id': 33}, {'category': 'Company & Job', 'level': 'Basic', 'question': 'What do you expect from this role?', 'what': ['Describe reasonable expectations for an entry-level position.'], 'structure': ['Responsibilities', 'Learning', 'Contribution'], 'sample': 'I expect to work on real responsibilities, learn professional processes and receive feedback that helps me improve. At the same time, I want to contribute reliably to the team and gradually become capable of handling more work independently.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not make the answer only about benefits.', 'id': 34}, {'category': 'Company & Job', 'level': 'Basic', 'question': 'What value can you bring as a fresher?', 'what': ['Show value beyond years of experience.'], 'structure': ['Skills', 'Learning speed', 'Responsibility', 'Contribution'], 'sample': "As a fresher, I can bring current academic knowledge, practical project experience and a willingness to learn the team's processes. I can contribute to well-defined tasks, ask questions when needed and improve quickly through feedback and practice.", 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not apologize for being a fresher.', 'id': 35}, {'category': 'Company & Job', 'level': 'Intermediate', 'question': 'What attracted you to this particular role?', 'what': ['Identify specific responsibilities that fit your interests.'], 'structure': ['Responsibility', 'Skill match', 'Learning opportunity'], 'sample': 'I was attracted by the combination of practical technical work and the opportunity to learn. The responsibilities match skills I have been building through coursework and projects, and the role can help me understand how those skills are used in a professional environment.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid saying that you applied to every opening.', 'id': 36}, {'category': 'Company & Job', 'level': 'Intermediate', 'question': 'How would you prepare before joining this role?', 'what': ['Show initiative before day one.'], 'structure': ['Role requirements', 'Skill gaps', 'Practice', 'Questions'], 'sample': 'I would review the key skills mentioned in the role description, strengthen any weak fundamentals and understand the tools commonly used for the work. I would also prepare questions so that I can understand expectations quickly after joining.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': "Do not claim to know the company's internal processes already.", 'id': 37}, {'category': 'Company & Job', 'level': 'Intermediate', 'question': 'What would you do in your first 30 days?', 'what': ['Give a practical onboarding approach.'], 'structure': ['Learn', 'Observe', 'Contribute', 'Review'], 'sample': 'In the first month, I would focus on understanding the product, team process and technical environment. I would complete assigned tasks carefully, ask useful questions, document what I learn and use feedback to improve my work.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not promise major changes before understanding the team.', 'id': 38}, {'category': 'Company & Job', 'level': 'Intermediate', 'question': 'What if the role requires a skill you have not used before?', 'what': ['Show how you handle skill gaps.'], 'structure': ['Understand', 'Learn', 'Practice', 'Apply'], 'sample': 'I would first understand how important the skill is for the immediate task. Then I would learn the required fundamentals from documentation or internal resources, practice a small example and ask a teammate for clarification where necessary before applying it to the actual work.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not say you can do everything without learning.', 'id': 39}, {'category': 'Company & Job', 'level': 'Intermediate', 'question': 'How would you contribute to a team project?', 'what': ['Explain collaboration and ownership.'], 'structure': ['Understand task', 'Communicate', 'Deliver', 'Update'], 'sample': "I would first understand my responsibility and how it connects with the team's work. I would communicate progress, raise blockers early, complete my part carefully and help with integration or testing when needed.", 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not describe teamwork as simply dividing tasks.', 'id': 40}, {'category': 'Company & Job', 'level': 'Advanced', 'question': 'How would you evaluate whether this role is a good fit?', 'what': ['Show that you evaluate work thoughtfully.'], 'structure': ['Responsibilities', 'Skills', 'Culture', 'Growth', 'Evidence'], 'sample': 'I would evaluate the actual responsibilities, the skills I can build, the way the team collaborates and whether I can contribute meaningfully. I would use the interview and onboarding information to understand the role rather than making assumptions.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not turn the answer into a list of demands.', 'id': 41}, {'category': 'Company & Job', 'level': 'Advanced', 'question': "What would you do if the company's priorities changed after you joined?", 'what': ['Show adaptability and communication.'], 'structure': ['Understand change', 'Reprioritize', 'Communicate', 'Deliver'], 'sample': 'I would first understand why the priority changed and what outcome is now most important. Then I would reprioritize my tasks, clarify deadlines and communicate any impact on existing work before moving ahead.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not resist change automatically.', 'id': 42}, {'category': 'Company & Job', 'level': 'Advanced', 'question': 'How would you explain a technical problem to a non-technical manager?', 'what': ['Show clear business-oriented communication.'], 'structure': ['Problem', 'Impact', 'Cause', 'Options', 'Next step'], 'sample': 'I would explain what happened in simple language, what impact it has on the user or business, what caused it at a high level and what options are available. I would finish with the recommended next step and expected timeline.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid unnecessary technical jargon.', 'id': 43}, {'category': 'Company & Job', 'level': 'Advanced', 'question': 'What questions would you ask before accepting a job offer?', 'what': ['Show that you evaluate responsibilities and expectations.'], 'structure': ['Role', 'Team', 'Growth', 'Work conditions', 'Next steps'], 'sample': 'I would ask about the main responsibilities, team structure, success expectations, learning opportunities and the typical workflow. I would also clarify important practical details such as work location, schedule and the next steps in the process.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Ask professional questions rather than only benefits-related questions.', 'id': 44}, {'category': 'Company & Job', 'level': 'Advanced', 'question': 'How would you handle a role that has both technical and non-technical responsibilities?', 'what': ['Show prioritization and willingness to support the team.'], 'structure': ['Understand priorities', 'Plan', 'Deliver', 'Learn'], 'sample': 'I would understand which responsibilities are most important and plan my time around them. I would complete both technical and supporting tasks professionally, while using the opportunity to improve communication, documentation and coordination skills.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not dismiss non-technical work as unimportant.', 'id': 45}, {'category': 'Behavioral & Situational', 'level': 'Basic', 'question': 'How do you handle pressure?', 'what': ['Explain a calm, practical method.'], 'structure': ['Prioritize', 'Break down', 'Focus', 'Communicate'], 'sample': 'When I feel pressure, I first identify the most important tasks and break them into smaller steps. I focus on one priority at a time and communicate early if a blocker may affect the deadline. This helps me stay organized instead of reacting emotionally.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid saying you never feel pressure.', 'id': 46}, {'category': 'Behavioral & Situational', 'level': 'Basic', 'question': 'How do you handle failure?', 'what': ['Show accountability and learning.'], 'structure': ['Accept', 'Analyze', 'Correct', 'Prevent'], 'sample': 'I try to understand exactly what went wrong instead of treating failure as the end of the task. I identify the cause, correct it and note what I can change next time. This helps turn a mistake into a practical learning experience.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not blame others for every failure.', 'id': 47}, {'category': 'Behavioral & Situational', 'level': 'Basic', 'question': 'How do you handle disagreement with a teammate?', 'what': ['Show respectful communication.'], 'structure': ['Understand', 'Discuss', 'Evidence', 'Agree'], 'sample': "I would first understand my teammate's reasoning and explain my own view calmly. We can compare the options against the project requirement or evidence and choose the approach that best supports the work. If needed, I would involve the appropriate senior.", 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not make the answer about winning an argument.', 'id': 48}, {'category': 'Behavioral & Situational', 'level': 'Basic', 'question': 'How do you manage multiple tasks?', 'what': ['Show prioritization and organization.'], 'structure': ['List', 'Prioritize', 'Schedule', 'Update'], 'sample': 'I list the tasks, identify deadlines and dependencies, and then prioritize the work that is both important and time-sensitive. I keep track of progress and communicate if priorities conflict so expectations remain clear.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not say you simply work on everything at once.', 'id': 49}, {'category': 'Behavioral & Situational', 'level': 'Basic', 'question': 'Tell me about a time you solved a difficult problem.', 'what': ['Use a real example with your actions.'], 'structure': ['Situation', 'Problem', 'Action', 'Result'], 'sample': 'In a project, I faced an issue where one part of the application was not behaving as expected. I checked the error step by step, isolated the responsible part and tested a smaller change before applying the fix. This helped me understand the importance of systematic debugging.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not only describe the problem; explain what you did.', 'id': 50}, {'category': 'Behavioral & Situational', 'level': 'Intermediate', 'question': 'Tell me about a time you received criticism.', 'what': ['Show that you can turn criticism into improvement.'], 'structure': ['Feedback', 'Understanding', 'Action', 'Result'], 'sample': 'I once received feedback that my work was technically correct but could be clearer for the user. I reviewed the interface, simplified some parts and asked for another review. It taught me that correctness and usability both matter.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not describe criticism as unfair without reflection.', 'id': 51}, {'category': 'Behavioral & Situational', 'level': 'Intermediate', 'question': 'Describe a situation where you had to learn quickly.', 'what': ['Show a structured learning approach.'], 'structure': ['Requirement', 'Learn', 'Practice', 'Deliver'], 'sample': 'When I needed to use a technology that was new to me, I first learned the core concepts, then followed a small example and changed it for my own requirement. I focused on the specific parts needed for the task and tested each step.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid claiming instant mastery.', 'id': 52}, {'category': 'Behavioral & Situational', 'level': 'Intermediate', 'question': 'What would you do if you were given an unrealistic deadline?', 'what': ['Balance commitment with honest communication.'], 'structure': ['Clarify', 'Estimate', 'Prioritize', 'Communicate'], 'sample': 'I would clarify the expected outcome and identify the most important deliverables. Then I would estimate the work and communicate what can realistically be completed by the deadline, including any trade-offs or support needed.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not silently promise an impossible result.', 'id': 53}, {'category': 'Behavioral & Situational', 'level': 'Intermediate', 'question': 'What would you do if you made a mistake in production?', 'what': ['Show responsibility and incident handling.'], 'structure': ['Contain', 'Inform', 'Fix', 'Verify', 'Learn'], 'sample': 'I would first help contain the impact and inform the appropriate person quickly. Then I would investigate the cause, apply a safe fix, verify the result and document what can prevent the same issue from happening again.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not hide the mistake.', 'id': 54}, {'category': 'Behavioral & Situational', 'level': 'Intermediate', 'question': 'Tell me about a time you worked with someone difficult.', 'what': ['Focus on behavior and professional communication.'], 'structure': ['Situation', 'Communication', 'Boundary', 'Result'], 'sample': 'I would focus on the work rather than the personality of the person. I would clarify expectations, keep communication specific and document important decisions. If the issue affected delivery, I would involve a senior with facts rather than personal complaints.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not attack the other person personally.', 'id': 55}, {'category': 'Behavioral & Situational', 'level': 'Advanced', 'question': 'What would you do if you strongly disagreed with your manager?', 'what': ['Show respectful challenge and commitment after a decision.'], 'structure': ['Understand', 'Evidence', 'Discuss', 'Align', 'Execute'], 'sample': "I would first make sure I understand the manager's reasoning. If I had evidence for another approach, I would present it respectfully and explain the trade-offs. Once a decision is made, I would support the agreed direction unless there is a serious risk that needs escalation.", 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not blindly agree or become confrontational.', 'id': 56}, {'category': 'Behavioral & Situational', 'level': 'Advanced', 'question': 'How would you handle a task when requirements are unclear?', 'what': ['Show requirement clarification and controlled progress.'], 'structure': ['Identify gaps', 'Ask', 'Confirm', 'Start small', 'Review'], 'sample': 'I would identify the specific parts that are unclear and ask focused questions. I would confirm the expected outcome and, where possible, start with a small part that can be reviewed early. This reduces rework caused by incorrect assumptions.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not make large assumptions silently.', 'id': 57}, {'category': 'Behavioral & Situational', 'level': 'Advanced', 'question': 'What would you do if a teammate was not contributing?', 'what': ['Balance empathy, communication and accountability.'], 'structure': ['Understand', 'Discuss', 'Support', 'Escalate if needed'], 'sample': 'I would first speak privately to understand whether there is a blocker or unclear responsibility. If I can help, I would. If the issue continues to affect the project, I would communicate the impact to the appropriate person with specific facts.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not immediately accuse the teammate.', 'id': 58}, {'category': 'Behavioral & Situational', 'level': 'Advanced', 'question': 'How would you prioritize two urgent tasks from different people?', 'what': ['Use impact, deadlines and dependency information.'], 'structure': ['Clarify urgency', 'Compare impact', 'Confirm priority', 'Execute'], 'sample': 'I would compare the actual deadlines, business impact and dependencies. If both genuinely conflict, I would explain the situation to the relevant people and confirm the priority instead of guessing. Then I would focus on the agreed task and keep the other person updated.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not choose based only on who asked first.', 'id': 59}, {'category': 'Behavioral & Situational', 'level': 'Advanced', 'question': 'Tell me about a decision you made with incomplete information.', 'what': ['Show practical judgment and risk awareness.'], 'structure': ['Known facts', 'Assumptions', 'Risk', 'Decision', 'Review'], 'sample': 'In a project, I sometimes had to proceed before every detail was known. I separated confirmed requirements from assumptions, chose a low-risk approach and tested it early. I then adjusted the solution when more information became available.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Acknowledge uncertainty instead of pretending to know everything.', 'id': 60}, {'category': 'Fresher Questions', 'level': 'Basic', 'question': 'You are a fresher. Why should we hire you?', 'what': ['Show readiness, learning ability and evidence from projects.'], 'structure': ['Foundation', 'Projects', 'Learning', 'Contribution'], 'sample': "Although I am a fresher, I have built a technical foundation through my studies and projects. These experiences have helped me practice development, debugging and problem-solving. I am willing to learn the company's processes and contribute responsibly while improving quickly through feedback.", 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not apologize for being a fresher.', 'id': 61}, {'category': 'Fresher Questions', 'level': 'Basic', 'question': 'What did you learn from your college projects?', 'what': ['Explain practical learning beyond textbook knowledge.'], 'structure': ['Project', 'Technical learning', 'Problem-solving', 'Result'], 'sample': 'My projects helped me understand how to convert requirements into features, connect different parts of an application and debug errors. I also learned that planning and testing are important because small changes can affect the whole application.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid only listing project names.', 'id': 62}, {'category': 'Fresher Questions', 'level': 'Basic', 'question': 'What was your role in your project?', 'what': ['Clearly explain your own contribution.'], 'structure': ['Responsibility', 'Action', 'Result'], 'sample': 'My role included working on the user interface, connecting features and testing the application. I also worked through errors during development and improved the parts assigned to me. This gave me practical experience in breaking a project into manageable tasks.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not claim the whole project if it was a team project.', 'id': 63}, {'category': 'Fresher Questions', 'level': 'Basic', 'question': 'How do you learn a new technology?', 'what': ['Show a repeatable learning method.'], 'structure': ['Fundamentals', 'Example', 'Practice', 'Project', 'Review'], 'sample': 'I start with the fundamentals and official or reliable documentation, then follow a small example. After that, I build a small feature using the concept and test it. Finally, I review what I learned and note the parts I still need to practice.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not say you learn only by watching videos.', 'id': 64}, {'category': 'Fresher Questions', 'level': 'Basic', 'question': 'What will you do if you do not know an interview answer?', 'what': ['Show honesty and problem-solving.'], 'structure': ['Acknowledge', 'Reason', 'Learning approach'], 'sample': 'If I do not know an answer, I would be honest about it. I would explain what I do know if it is relevant, and I would ask for the correct concept or make a note to learn it after the interview.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not guess confidently when you do not know.', 'id': 65}, {'category': 'Fresher Questions', 'level': 'Intermediate', 'question': 'Which project are you most confident explaining?', 'what': ['Choose one project and demonstrate ownership.'], 'structure': ['Problem', 'Solution', 'Role', 'Challenge', 'Learning'], 'sample': 'I am most confident explaining a web project because I understand its purpose, structure and the problems I faced while building it. I can explain my contribution, how the main features work and what I would improve in a future version.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Be ready for follow-up technical questions.', 'id': 66}, {'category': 'Fresher Questions', 'level': 'Intermediate', 'question': 'What technical skill are you strongest in?', 'what': ['Be honest about your current level and evidence.'], 'structure': ['Skill', 'Evidence', 'Current level', 'Next step'], 'sample': 'I am currently most comfortable with frontend fundamentals such as HTML, CSS and JavaScript. I have used them in projects and understand how to build and style interactive pages. I am continuing to improve my JavaScript logic and backend understanding.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not call yourself advanced without evidence.', 'id': 67}, {'category': 'Fresher Questions', 'level': 'Intermediate', 'question': 'What technical skill do you need to improve?', 'what': ['Show a specific development plan.'], 'structure': ['Gap', 'Practice', 'Project', 'Measurement'], 'sample': 'I want to improve my programming logic and problem-solving speed. I am practicing smaller problems regularly, writing the logic step by step and applying the concepts in projects so that I can become more confident with unfamiliar requirements.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid saying you have no technical gaps.', 'id': 68}, {'category': 'Fresher Questions', 'level': 'Intermediate', 'question': 'How do you debug a program you do not understand?', 'what': ['Show systematic debugging.'], 'structure': ['Reproduce', 'Isolate', 'Inspect', 'Test', 'Verify'], 'sample': 'I first reproduce the problem and read the error carefully. Then I isolate the smallest part causing the issue, inspect inputs and outputs and test one change at a time. After fixing it, I verify the original requirement and check related cases.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not randomly change many lines at once.', 'id': 69}, {'category': 'Fresher Questions', 'level': 'Intermediate', 'question': 'What would you do if your first job requires a technology you have never used?', 'what': ['Show willingness without overclaiming.'], 'structure': ['Understand requirement', 'Fundamentals', 'Practice', 'Apply'], 'sample': 'I would identify exactly which parts of the technology are needed for the role, learn those fundamentals and practice them with a small example. I would ask experienced teammates for guidance where necessary and gradually apply the knowledge to real tasks.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not promise immediate expertise.', 'id': 70}, {'category': 'Fresher Questions', 'level': 'Advanced', 'question': 'How would you explain your project to a technical interviewer?', 'what': ['Give a structured technical overview.'], 'structure': ['Problem', 'Architecture', 'Stack', 'Key feature', 'Challenge', 'Result'], 'sample': 'I would first explain the problem the project solves, then the architecture and technologies used. I would highlight one or two important features, explain a technical challenge I solved and finish with the result and what I would improve next.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not spend the entire answer on the project background.', 'id': 71}, {'category': 'Fresher Questions', 'level': 'Advanced', 'question': 'How would you improve a project you already completed?', 'what': ['Show evaluation and prioritization.'], 'structure': ['Observe', 'Identify', 'Prioritize', 'Improve', 'Measure'], 'sample': 'I would first collect feedback and observe where users or developers face difficulty. Then I would prioritize improvements based on impact, such as usability, performance, security or maintainability. I would implement the highest-value changes and test them before moving to lower-priority items.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not list improvements without explaining why.', 'id': 72}, {'category': 'Fresher Questions', 'level': 'Advanced', 'question': 'What would you do if you discovered copied code you could not explain?', 'what': ['Show ownership and technical integrity.'], 'structure': ['Understand', 'Verify', 'Rewrite if needed', 'Document'], 'sample': 'I would identify which parts I do not understand, study the relevant concept and trace how the code works. If necessary, I would rewrite the section in a way I can maintain and test it. I would also document the reasoning so the code is not a black box.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not pretend to understand code you have not reviewed.', 'id': 73}, {'category': 'Fresher Questions', 'level': 'Advanced', 'question': 'How do you decide whether a project feature is worth building?', 'what': ['Use user value and effort rather than adding features randomly.'], 'structure': ['User need', 'Impact', 'Effort', 'Risk', 'Priority'], 'sample': 'I would first ask what problem the feature solves and who benefits from it. Then I would consider effort, dependencies and risks. If the feature has low value compared with its cost, I would prioritize a more useful improvement first.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Avoid equating more features with a better project.', 'id': 74}, {'category': 'Fresher Questions', 'level': 'Advanced', 'question': 'What would you do if you received a technical task with no solution path?', 'what': ['Show problem decomposition and research.'], 'structure': ['Clarify', 'Break down', 'Research', 'Prototype', 'Review'], 'sample': 'I would clarify the expected outcome, break the task into smaller questions and research the relevant concepts. I would build a small prototype to test the uncertain part and then discuss the findings with a senior or teammate before implementing the full solution.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not wait indefinitely for someone to provide the answer.', 'id': 75}, {'category': 'Workplace Readiness', 'level': 'Basic', 'question': 'Are you comfortable working in a team?', 'what': ['Show collaboration with a concrete behavior.'], 'structure': ['Role', 'Communication', 'Support', 'Result'], 'sample': 'Yes. I am comfortable working in a team because I can take responsibility for my part, communicate progress and ask for help when needed. I also understand that a good team requires listening to different views and keeping the shared goal more important than personal preference.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not say teamwork simply means agreeing with everyone.', 'id': 76}, {'category': 'Workplace Readiness', 'level': 'Basic', 'question': 'Are you comfortable with relocation?', 'what': ['Answer honestly while showing practical flexibility.'], 'structure': ['Current position', 'Flexibility', 'Practical consideration'], 'sample': 'I am open to discussing relocation depending on the role and practical requirements. I would like to understand the work location, schedule and support available, and then make a clear decision based on the actual opportunity.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not promise relocation if it is not possible for you.', 'id': 77}, {'category': 'Workplace Readiness', 'level': 'Basic', 'question': 'How do you communicate when you need help?', 'what': ['Show that you attempt first and ask clearly.'], 'structure': ['Understand', 'Attempt', 'Specific question', 'Follow-up'], 'sample': 'I first try to understand the problem and make a reasonable attempt. If I am still blocked, I explain what I tried, share the exact point I do not understand and ask a focused question. This makes it easier for the other person to help quickly.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not wait until a deadline is missed.', 'id': 78}, {'category': 'Workplace Readiness', 'level': 'Basic', 'question': 'How do you manage your time?', 'what': ['Explain a simple planning method.'], 'structure': ['Tasks', 'Priority', 'Time blocks', 'Review'], 'sample': 'I list my tasks and identify deadlines and priority. I divide larger work into smaller steps and keep track of what is completed. At the end, I review pending work and adjust the plan for the next day.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not depend only on memory for multiple deadlines.', 'id': 79}, {'category': 'Workplace Readiness', 'level': 'Basic', 'question': 'What does professionalism mean to you?', 'what': ['Define it through behavior.'], 'structure': ['Reliability', 'Communication', 'Respect', 'Responsibility'], 'sample': 'For me, professionalism means being reliable, respectful and responsible for my work. It includes meeting commitments, communicating clearly, accepting feedback, respecting time and maintaining a positive working relationship with teammates.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not define professionalism only as formal clothing.', 'id': 80}, {'category': 'Workplace Readiness', 'level': 'Intermediate', 'question': 'How do you handle a teammate who communicates poorly?', 'what': ['Show patience and direct clarification.'], 'structure': ['Clarify', 'Confirm', 'Document', 'Follow up'], 'sample': 'I would first clarify important points directly and confirm my understanding. For important tasks, I would summarize decisions in writing so there is a shared reference. If communication continues to block the work, I would raise the issue professionally.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not respond with the same poor communication.', 'id': 81}, {'category': 'Workplace Readiness', 'level': 'Intermediate', 'question': 'How do you respond when priorities change during the day?', 'what': ['Show controlled reprioritization.'], 'structure': ['Review', 'Compare', 'Replan', 'Communicate'], 'sample': 'I review which task has become more important, compare the impact on existing deadlines and replan my work. If the change affects another commitment, I communicate it early rather than letting someone discover the delay later.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not keep following an old plan without checking priorities.', 'id': 82}, {'category': 'Workplace Readiness', 'level': 'Intermediate', 'question': 'How would you handle repetitive work?', 'what': ['Show reliability while looking for useful improvements.'], 'structure': ['Deliver', 'Accuracy', 'Improve', 'Learn'], 'sample': "I would complete repetitive work carefully because accuracy still matters. Once I understand the process, I would look for safe ways to make it more efficient, such as templates, checklists or simple automation, while following the team's process.", 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not say repetitive tasks are beneath you.', 'id': 83}, {'category': 'Workplace Readiness', 'level': 'Intermediate', 'question': 'How do you keep track of your responsibilities?', 'what': ['Use a reliable tracking method.'], 'structure': ['Capture', 'Prioritize', 'Update', 'Review'], 'sample': 'I use a task list or similar tracking method with deadlines and priority. I update it as work changes and review it regularly so that important tasks and follow-ups are not missed.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not rely only on memory when tasks increase.', 'id': 84}, {'category': 'Workplace Readiness', 'level': 'Intermediate', 'question': 'What would you do if you were asked to work outside your comfort zone?', 'what': ['Show willingness with sensible boundaries.'], 'structure': ['Understand', 'Learn', 'Attempt', 'Ask', 'Deliver'], 'sample': 'I would understand what is expected and identify what I need to learn. I would make a structured attempt, ask focused questions when blocked and keep the relevant person updated. Working outside my comfort zone is also an opportunity to expand my skills.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not pretend that unfamiliar work needs no learning.', 'id': 85}, {'category': 'Workplace Readiness', 'level': 'Advanced', 'question': 'How would you handle a conflict between two teammates?', 'what': ['Show neutrality and focus on the work.'], 'structure': ['Listen separately', 'Identify issue', 'Common goal', 'Agreement', 'Escalate if needed'], 'sample': 'I would listen to both sides and separate personal disagreement from the actual work issue. I would bring the discussion back to the shared goal, clarify responsibilities and help identify a practical agreement. If the conflict continued to affect delivery, I would involve the appropriate manager.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not take sides without understanding the facts.', 'id': 86}, {'category': 'Workplace Readiness', 'level': 'Advanced', 'question': 'How would you protect quality when working under time pressure?', 'what': ['Show risk-based quality control.'], 'structure': ['Prioritize critical checks', 'Test', 'Communicate trade-offs', 'Follow up'], 'sample': 'I would identify the most critical functionality and risks first, then focus testing on those areas. If time limits force a trade-off, I would communicate it clearly and document follow-up work rather than silently accepting unnecessary risk.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not sacrifice all testing just to finish quickly.', 'id': 87}, {'category': 'Workplace Readiness', 'level': 'Advanced', 'question': 'How would you respond if a teammate asked you to hide a mistake?', 'what': ['Show integrity and constructive escalation.'], 'structure': ['Understand', 'Refuse concealment', 'Report appropriately', 'Fix'], 'sample': 'I would not hide a mistake if it could affect the team, customer or system. I would encourage the teammate to report it and help focus on fixing the problem. If necessary, I would inform the appropriate person with facts and without making the situation personal.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not shame the teammate; focus on the risk and solution.', 'id': 88}, {'category': 'Workplace Readiness', 'level': 'Advanced', 'question': 'How would you build trust with a new team?', 'what': ['Show consistent professional behavior.'], 'structure': ['Listen', 'Deliver', 'Communicate', 'Support', 'Improve'], 'sample': 'I would first observe how the team works and listen carefully. Then I would build trust by completing commitments, communicating progress honestly, helping when appropriate and being open to feedback. Consistency over time is more important than trying to impress people quickly.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not expect trust immediately.', 'id': 89}, {'category': 'Workplace Readiness', 'level': 'Advanced', 'question': 'How would you handle confidential information at work?', 'what': ['Show awareness of access and information security.'], 'structure': ['Need-to-know', 'Approved channels', 'Secure handling', 'Report issues'], 'sample': 'I would only access information required for my role, use approved systems and avoid sharing it through personal or unauthorized channels. If I noticed accidental exposure or a security concern, I would report it through the appropriate process immediately.', 'avoid': ['Avoid vague or memorized answers.', 'Keep your answer relevant to the question.', 'Use a genuine example when possible.'], 'tip': 'Do not share confidential information casually even with friends or colleagues.', 'id': 90}]

    return render_template(
        "hr.html",
        hr_categories=hr_categories,
        total_questions=len(hr_categories)
    )


# MOCK INTERVIEW
# ============================================================

@app.route(
    "/mock-interview",
    methods=["GET", "POST"]
)
def mock_interview():

    guard = login_required()
    if guard:
        return guard

    interview_data = {
        "HR Interview": [
            {"question": "Tell me about a situation where you received negative feedback. How did you respond to it?", "keywords": ["feedback", "improve", "learn", "mistake", "change"]},
            {"question": "Suppose you disagree with a team member about an important decision. How would you handle the situation?", "keywords": ["discuss", "communicate", "listen", "team", "solution"]},
            {"question": "Describe a situation where you had to complete an important task under a tight deadline.", "keywords": ["deadline", "priority", "plan", "time", "complete"]},
            {"question": "If you are assigned a task that you have never done before, what steps would you take?", "keywords": ["learn", "research", "understand", "help", "practice"]},
            {"question": "Tell me about a failure or mistake you made in a project and what you learned from it.", "keywords": ["mistake", "failure", "learn", "improve", "solution"]},
            {"question": "How would you handle a situation where your team is unable to complete a project on time?", "keywords": ["team", "plan", "priority", "communicate", "deadline"]},
            {"question": "Why should we hire you over another candidate who has similar technical skills?", "keywords": ["learn", "adapt", "responsible", "skills", "contribute"]},
            {"question": "If you are given two important tasks at the same time, how would you decide which one to complete first?", "keywords": ["priority", "deadline", "important", "plan", "time"]},
            {"question": "How would you react if you were asked to work on a technology that you have never used before?", "keywords": ["learn", "research", "practice", "documentation", "adapt"]},
            {"question": "What would you do if you realized that your approach to a task was wrong after spending significant time on it?", "keywords": ["mistake", "analyze", "change", "learn", "solution"]}
        ],
        "Technical Interview": [
            {"question": "A web application works correctly on your local system but fails after deployment. What would you check first and why?", "keywords": ["error", "logs", "configuration", "environment", "dependencies"]},
            {"question": "Suppose a website becomes very slow when many users access it at the same time. What possible causes would you investigate?", "keywords": ["server", "database", "network", "load", "performance"]},
            {"question": "What is the difference between authentication and authorization? Give a practical example.", "keywords": ["authentication", "authorization", "identity", "permission", "access"]},
            {"question": "If a database query takes too long to return results, how would you investigate and improve its performance?", "keywords": ["query", "index", "database", "optimize", "execution"]},
            {"question": "Explain what happens when a user enters a website URL in the browser and presses Enter.", "keywords": ["dns", "server", "request", "response", "browser"]},
            {"question": "What is the difference between a process and a thread, and where might multiple threads be useful?", "keywords": ["process", "thread", "memory", "execution", "parallel"]},
            {"question": "Suppose your application suddenly starts returning HTTP 500 errors. How would you troubleshoot the problem?", "keywords": ["server", "logs", "error", "code", "debug"]},
            {"question": "Why is input validation important in a web application? What problems can occur if it is missing?", "keywords": ["validation", "security", "input", "attack", "data"]},
            {"question": "What is cloud computing, and why might an organization choose cloud services instead of maintaining physical servers?", "keywords": ["cloud", "server", "scalability", "cost", "resources"]},
            {"question": "If an application needs to handle increasing traffic, what technical approaches could be used to improve its scalability?", "keywords": ["scaling", "load", "server", "database", "resources"]}
        ],
        "General Fresher": [
            {"question": "Describe a project where you faced a technical or practical problem. How did you identify and solve it?", "keywords": ["project", "problem", "solution", "debug", "learn"]},
            {"question": "If you are given a task with unclear requirements, what would you do before starting the implementation?", "keywords": ["requirements", "clarify", "understand", "questions", "plan"]},
            {"question": "How do you approach learning a completely new technology within a short period?", "keywords": ["learn", "documentation", "practice", "research", "project"]},
            {"question": "Tell me about a time when you had to work with someone whose working style was different from yours.", "keywords": ["team", "communicate", "adapt", "respect", "solution"]},
            {"question": "If you make a mistake that affects your team's work, what would you do?", "keywords": ["mistake", "responsibility", "inform", "solution", "learn"]},
            {"question": "How would you manage your time if you had multiple assignments or tasks with different deadlines?", "keywords": ["priority", "deadline", "schedule", "plan", "time"]},
            {"question": "What would you do if you were unable to solve a technical problem even after trying several approaches?", "keywords": ["research", "debug", "documentation", "help", "analyze"]},
            {"question": "How would you explain a technical concept to a person who does not have a technical background?", "keywords": ["simple", "example", "understand", "explain", "communication"]},
            {"question": "What steps would you take before submitting a project that will be reviewed by someone else?", "keywords": ["test", "check", "error", "review", "quality"]},
            {"question": "As a fresher, what do you think is more important in your first job: learning quickly or proving your existing skills? Explain your choice.", "keywords": ["learn", "skills", "experience", "adapt", "growth"]}
        ]
    }

    def evaluate_mock_answer(item, answer):
        import re
        text = answer.strip()
        lower = text.lower()
        words = re.findall(r"\b[a-zA-Z][a-zA-Z'-]*\b", lower)
        word_count = len(words)
        keywords = item.get("keywords", [])
        matched_keywords = [k for k in keywords if re.search(r"\b" + re.escape(k.lower()) + r"\b", lower)]

        length_score = 2 if word_count >= 45 else 1 if word_count >= 20 else 0
        relevance_score = round((len(matched_keywords) / len(keywords)) * 4) if keywords else 2
        relevance_score = max(0, min(4, relevance_score))

        structure_words = ["because", "first", "then", "after", "finally", "for example", "therefore", "so", "also"]
        structure_hits = sum(1 for phrase in structure_words if phrase in lower)
        structure_score = 2 if word_count >= 30 and structure_hits >= 2 else 1 if word_count >= 15 else 0

        practical_words = ["example", "project", "experience", "learned", "result", "solution", "step", "steps", "tested", "check", "research", "practice"]
        practical_hits = sum(1 for phrase in practical_words if re.search(r"\b" + re.escape(phrase) + r"\b", lower))
        completeness_score = 2 if word_count >= 35 and practical_hits >= 2 else 1 if word_count >= 15 and practical_hits >= 1 else 0

        score = max(0, min(10, length_score + relevance_score + structure_score + completeness_score))

        good_points, missing_points, improvement_points = [], [], []
        if word_count >= 20:
            good_points.append("Your answer has enough detail to review.")
        else:
            missing_points.append("Your answer is too short.")
            improvement_points.append("Add 2 or 3 more clear points.")
        if matched_keywords:
            good_points.append("You covered: " + ", ".join(matched_keywords[:3]) + ".")
        else:
            missing_points.append("Your answer does not cover the main points of the question.")
            improvement_points.append("Answer the question directly and include the main points.")
        if structure_hits >= 2:
            good_points.append("Your answer has a clear flow.")
        else:
            improvement_points.append("Keep the answer in a simple order: situation, action and result.")
        if practical_hits >= 2:
            good_points.append("You included practical detail.")
        else:
            missing_points.append("A practical example or clear action is missing.")
            improvement_points.append("Add one small example or explain what you would actually do.")

        heading = "Strong answer" if score >= 8 else "Good answer, but can improve" if score >= 6 else "Needs some improvement" if score >= 4 else "Needs more practice"
        better_answer = (
            "A stronger answer should directly address the question and explain the main points such as "
            + ", ".join(keywords[:4]) + ". Add a short example and explain the result."
            if keywords else
            "A stronger answer should directly answer the question, give a clear reason, and include a short example."
        )
        feedback = (
            f"{heading}\n\nScore: {score}/10\n\n"
            f"What was good:\n- {(chr(10) + '- ').join(good_points) if good_points else 'Keep the answer focused on the question.'}\n\n"
            f"What is missing:\n- {(chr(10) + '- ').join(missing_points) if missing_points else 'No major point is missing.'}\n\n"
            f"How to improve:\n- {(chr(10) + '- ').join(improvement_points) if improvement_points else 'Keep the same clear structure and add useful details.'}\n\n"
            f"Better answer idea:\n{better_answer}"
        )
        return score, feedback

    if request.method == "GET":
        interview_type = request.args.get("type", "").strip()
        finish = request.args.get("finish", "0") == "1"
        state = session.get("mock_interview_state")

        if finish:
            if not state or state.get("type") != interview_type:
                return redirect(url_for("mock_interview"))
            scores = state.get("scores", [])
            overall_score = round(sum(scores) / len(scores), 1) if scores else 0
            answered_questions = len(scores)
            total_questions = len(interview_data.get(interview_type, []))
            session.pop("mock_interview_state", None)
            return render_template("mock_interview.html", interview_data=False, mock_result=True, interview_type=interview_type, overall_score=overall_score, total_questions=total_questions, answered_questions=answered_questions, feedback=False)

        if interview_type not in interview_data:
            session.pop("mock_interview_state", None)
            return render_template("mock_interview.html", interview_data=False, mock_result=False)

        questions = interview_data[interview_type]
        if not state or state.get("type") != interview_type:
            state = {"type": interview_type, "current_question": 1, "scores": []}
            session["mock_interview_state"] = state

        try:
            question_number = int(request.args.get("question_number", 1))
        except (TypeError, ValueError):
            question_number = 1
        question_number = max(1, min(question_number, len(questions)))
        state["current_question"] = question_number
        session["mock_interview_state"] = state

        return render_template("mock_interview.html", interview_data=True, mock_result=False, interview_type=interview_type, question=questions[question_number - 1]["question"], question_number=question_number, total_questions=len(questions), previous_score=None, previous_feedback=None, next_question=question_number < len(questions))

    interview_type = request.form.get("interview_type", "").strip()
    answer = request.form.get("answer", "").strip()
    state = session.get("mock_interview_state")
    if not state or state.get("type") != interview_type:
        return redirect(url_for("mock_interview"))

    questions = interview_data.get(interview_type, [])
    try:
        question_number = int(request.form.get("question_number", 1))
    except (TypeError, ValueError):
        question_number = 1
    if question_number < 1 or question_number > len(questions):
        return redirect(url_for("mock_interview", type=interview_type))

    item = questions[question_number - 1]
    question = item["question"]

    if not answer:
        flash("Please write your answer before checking.", "error")
        return render_template("mock_interview.html", interview_data=True, mock_result=False, interview_type=interview_type, question=question, question_number=question_number, total_questions=len(questions), previous_score=None, previous_feedback=None, next_question=question_number < len(questions))

    score, feedback = evaluate_mock_answer(item, answer)
    connection = get_db()
    connection.execute("""INSERT INTO mock_answers (user_id, interview_type, question, answer, score) VALUES (?, ?, ?, ?, ?)""", (session["user"]["id"], interview_type, question, answer, score))
    connection.commit()
    connection.close()

    state["scores"].append(score)
    state["current_question"] = question_number
    session["mock_interview_state"] = state

    return render_template("mock_interview.html", interview_data=True, mock_result=False, interview_type=interview_type, question=question, question_number=question_number, total_questions=len(questions), answer=answer, previous_score=score, previous_feedback=feedback, next_question=question_number < len(questions))


@app.route("/profile")
def profile():

    guard = login_required()

    if guard:
        return guard

    connection = get_db()

    stats = connection.execute(
        """
        SELECT
            COUNT(*) AS attempts,
            COALESCE(MAX(score), 0) AS best_score
        FROM quiz_attempts
        WHERE user_id = ?
        """,
        (session["user"]["id"],)
    ).fetchone()

    connection.close()

    return render_template(
        "profile.html",
        stats=stats
    )


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    init_db()

    app.run(
        debug=False
    )