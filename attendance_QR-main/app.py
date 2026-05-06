from flask import Flask, render_template, request, redirect, url_for, session as login_session, g, flash, Response, send_file
import sqlite3
import os
import secrets
from datetime import datetime
from flask_socketio import SocketIO, emit
from flask_mail import Mail, Message
import openpyxl
from openpyxl.styles import Font, Alignment
import io

DATABASE = "attendance.db"

app = Flask(__name__)
app.secret_key = "change_this_to_a_random_secret_key"

# Mail Configuration (User needs to fill this)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your_email@gmail.com'  # REPLACE THIS
app.config['MAIL_PASSWORD'] = 'your_app_password'     # REPLACE THIS
app.config['MAIL_DEFAULT_SENDER'] = 'your_email@gmail.com'

mail = Mail(app)
socketio = SocketIO(app)


# ---------- DB Helpers ----------

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS admins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll_no TEXT NOT NULL,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_name TEXT NOT NULL,
    session_date TEXT NOT NULL,
    token TEXT UNIQUE NOT NULL,
    is_open INTEGER NOT NULL DEFAULT 1,
    allowed_ip TEXT,
    allowed_network TEXT,
    course TEXT,
    year TEXT,
    division TEXT,
    subject TEXT,
    latitude REAL,
    longitude REAL,
    radius INTEGER DEFAULT 50
);

CREATE TABLE IF NOT EXISTS student_users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll_no TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id INTEGER NOT NULL,
    student_id INTEGER NOT NULL,
    timestamp TEXT NOT NULL,
    UNIQUE(session_id, student_id),
    FOREIGN KEY(session_id) REFERENCES sessions(id),
    FOREIGN KEY(student_id) REFERENCES students(id)
);
"""


def init_db():
    db = get_db()
    db.executescript(SCHEMA_SQL)
    # default admin user
    db.execute(
        "INSERT OR IGNORE INTO admins (username, password) VALUES (?, ?)",
        ("admin", "admin123"),  # username: admin, password: admin123
    )
    db.commit()


def check_migrations():
    db = get_db()
    # Check if allowed_ip column exists in sessions table
    try:
        db.execute("SELECT allowed_ip FROM sessions LIMIT 1")
    except sqlite3.OperationalError:
        # Column missing, add it
        db.execute("ALTER TABLE sessions ADD COLUMN allowed_ip TEXT")
        db.commit()

    # Check for new columns (course, year, division, subject)
    try:
        db.execute("SELECT course FROM sessions LIMIT 1")
    except sqlite3.OperationalError:
        db.execute("ALTER TABLE sessions ADD COLUMN course TEXT")
        db.execute("ALTER TABLE sessions ADD COLUMN year TEXT")
        db.execute("ALTER TABLE sessions ADD COLUMN division TEXT")
        db.execute("ALTER TABLE sessions ADD COLUMN subject TEXT")
        db.commit()

    # Check for GPS columns
    try:
        db.execute("SELECT latitude FROM sessions LIMIT 1")
    except sqlite3.OperationalError:
        db.execute("ALTER TABLE sessions ADD COLUMN latitude REAL")
        db.execute("ALTER TABLE sessions ADD COLUMN longitude REAL")
        db.execute("ALTER TABLE sessions ADD COLUMN radius INTEGER DEFAULT 50")
        db.commit()
    
    # Check for allowed_network column
    try:
        db.execute("SELECT allowed_network FROM sessions LIMIT 1")
    except sqlite3.OperationalError:
        db.execute("ALTER TABLE sessions ADD COLUMN allowed_network TEXT")
        db.commit()

    # Create teachers table if not exists (check_migrations hook)
    db.execute("""
    CREATE TABLE IF NOT EXISTS teachers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)
    db.commit()
    
    # Create student_users table if not exists (it might be missing if db existed)
    db.execute("""
    CREATE TABLE IF NOT EXISTS student_users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        roll_no TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)
    db.commit()


def setup():
    if not os.path.exists(DATABASE):
        init_db()
    else:
        # ensure schema exists even if db file created empty
        init_db()
        check_migrations()


# ---------- Auth Helpers ----------

def login_required(view_func):
    def wrapper(*args, **kwargs):
        if "admin_id" not in login_session and "teacher_id" not in login_session:
            return redirect(url_for("login"))
        return view_func(*args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper

def student_login_required(view_func):
    def wrapper(*args, **kwargs):
        if "student_id" not in login_session:
            flash("Please login to mark attendance")
            return redirect(url_for("student_login", next=request.url))
        return view_func(*args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper

import math

def haversine(lat1, lon1, lat2, lon2):
    R = 6371000  # radius of Earth in meters
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    a = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    d = R * c
    return d


# ---------- Routes ----------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        db = get_db()
        admin = db.execute(
            "SELECT * FROM admins WHERE username = ? AND password = ?",
            (username, password)
        ).fetchone()

        if admin:
            login_session["admin_id"] = admin["id"]
            login_session["username"] = admin["username"]
            login_session["role"] = "admin"
            return redirect(url_for("admin_dashboard"))
        else:
            flash("Invalid username or password")

    return render_template("login.html")


@app.route("/admin/logout")
def logout():
    login_session.clear()
    return redirect(url_for("login"))


@app.route("/teacher/login", methods=["GET", "POST"])
def teacher_login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        db = get_db()
        teacher = db.execute(
            "SELECT * FROM teachers WHERE email = ? AND password = ?",
            (email, password)
        ).fetchone()

        if teacher:
            login_session["teacher_id"] = teacher["id"]
            login_session["username"] = teacher["name"]
            login_session["role"] = "teacher"
            return redirect(url_for("admin_dashboard"))
        else:
            flash("Invalid email or password")

    return render_template("teacher_login.html")


@app.route("/admin/add_teacher", methods=["GET", "POST"])
@login_required
def add_teacher():
    # Only Admin can add teachers
    if "admin_id" not in login_session:
        flash("Only Admins can add teachers.")
        return redirect(url_for("admin_dashboard"))

    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        
        db = get_db()
        try:
            db.execute(
                "INSERT INTO teachers (name, email, password) VALUES (?, ?, ?)",
                (name, email, password)
            )
            db.commit()
            flash("Teacher added successfully!")
            return redirect(url_for("manage_teachers"))
        except sqlite3.IntegrityError:
            flash("Email already exists!")
            
    return render_template("add_teacher.html")


@app.route("/admin/manage_teachers")
@login_required
def manage_teachers():
    if "admin_id" not in login_session:
        flash("Only Admins can manage teachers.")
        return redirect(url_for("admin_dashboard"))
        
    db = get_db()
    teachers = db.execute("SELECT * FROM teachers ORDER BY name").fetchall()
    return render_template("manage_teachers.html", teachers=teachers)


@app.route("/admin/edit_teacher/<int:teacher_id>", methods=["GET", "POST"])
@login_required
def edit_teacher(teacher_id):
    if "admin_id" not in login_session:
        flash("Only Admins can edit teachers.")
        return redirect(url_for("admin_dashboard"))
        
    db = get_db()
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        
        try:
            db.execute(
                "UPDATE teachers SET name = ?, email = ? WHERE id = ?",
                (name, email, teacher_id)
            )
            db.commit()
            flash("Teacher updated successfully!")
            return redirect(url_for("manage_teachers"))
        except sqlite3.IntegrityError:
            flash("Email already exists!")
            
    teacher = db.execute("SELECT * FROM teachers WHERE id = ?", (teacher_id,)).fetchone()
    if not teacher:
        flash("Teacher not found")
        return redirect(url_for("manage_teachers"))
        
    return render_template("edit_teacher.html", teacher=teacher)


@app.route("/admin/delete_teacher/<int:teacher_id>", methods=["POST"])
@login_required
def delete_teacher(teacher_id):
    if "admin_id" not in login_session:
        flash("Only Admins can delete teachers.")
        return redirect(url_for("admin_dashboard"))
        
    db = get_db()
    db.execute("DELETE FROM teachers WHERE id = ?", (teacher_id,))
    db.commit()
    flash("Teacher removed successfully!")
    return redirect(url_for("manage_teachers"))


@app.route("/admin/dashboard", methods=["GET"])
@login_required
def admin_dashboard():
    # If it is a Teacher, show specific Teacher Dashboard with session controls
    if login_session.get("role") == "teacher":
        db = get_db()
        current_session = db.execute(
            "SELECT * FROM sessions WHERE is_open = 1 ORDER BY id DESC LIMIT 1"
        ).fetchone()

        attendance_url = None
        live_attendance = []
        
        if current_session:
            # URL that will be encoded in the QR code
            attendance_url = url_for(
                "student_attend", token=current_session["token"], _external=True
            )
            # Load recent attendance for the current session to show in live attendance
            live_attendance = db.execute(
                """
                SELECT s.roll_no, s.name, a.timestamp
                FROM attendance a
                JOIN students s ON a.student_id = s.id
                WHERE a.session_id = ?
                ORDER BY a.id DESC
                LIMIT 100
                """,
                (current_session["id"],)
            ).fetchall()

        return render_template(
            "teacher_dashboard.html",
            username=login_session.get("username"),
            current_session=current_session,
            attendance_url=attendance_url,
            live_attendance=live_attendance,
        )
    
    # If Admin, show Admin Dashboard (User Management, Reports only)
    return render_template(
        "admin_dashboard_v2.html",
        username=login_session.get("username")
    )


@app.route("/admin/start_session", methods=["POST"])
@login_required
def start_session():
    course = request.form.get("course", "").strip()
    year = request.form.get("year", "").strip()
    division = request.form.get("division", "").strip()
    subject = request.form.get("subject", "").strip()
    
    # Construct display name
    class_name = f"{course} {year} ({division}) - {subject}"
    
    enforce_ip = request.form.get("enforce_ip") == "on"
    
    latitude = request.form.get("latitude")
    longitude = request.form.get("longitude")
    
    token = secrets.token_urlsafe(8)
    session_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Network IP-based restriction
    allowed_ip = None
    if enforce_ip:
        # Capture the Admin's IP who is starting the session
        allowed_ip = request.headers.get('X-Forwarded-For', request.remote_addr)

    db = get_db()
    # close any open sessions first (optional)
    db.execute("UPDATE sessions SET is_open = 0 WHERE is_open = 1")
    db.execute("UPDATE sessions SET is_open = 0 WHERE is_open = 1")
    # store allowed_network (e.g., 'cellular' or 'wifi') if enforce_ip is set and connection_type provided
    allowed_network = None
    if enforce_ip:
        allowed_network = request.form.get('connection_type') or None

    radius = request.form.get("radius")
    if not radius:
        radius = 12 # Default
    
    db.execute(
        "INSERT INTO sessions (class_name, session_date, token, is_open, allowed_ip, allowed_network, course, year, division, subject, latitude, longitude, radius) VALUES (?, ?, ?, 1, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (class_name, session_date, token, allowed_ip, allowed_network, course, year, division, subject, latitude, longitude, radius),
    )
    db.commit()

    return redirect(url_for("admin_dashboard"))


@app.route("/admin/close_session", methods=["POST"])
@login_required
def close_session():
    db = get_db()
    db.execute("UPDATE sessions SET is_open = 0 WHERE is_open = 1")
    db.commit()
    return redirect(url_for("admin_dashboard"))


@app.route("/session/<token>/attend", methods=["GET", "POST"])
@student_login_required
def student_attend(token):
    db = get_db()
    session_row = db.execute(
        "SELECT * FROM sessions WHERE token = ? AND is_open = 1",
        (token,)
    ).fetchone()

    if not session_row:
        return "Session is closed or invalid token.", 400

    # IP-based access control
    if session_row["allowed_ip"]:
        student_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
        admin_ip = session_row["allowed_ip"]
        
        print(f"DEBUG: Check Network - Admin: {admin_ip}, Student: {student_ip}")

        # Helper to check if IPs are on same subnet (simple /16 check - allows same WiFi but different VLANs)
        def is_same_network(ip1, ip2):
            if ip1 == ip2:
                return True
            # Check for local IPv4 subnet (comparing first 2 octets for /16 network)
            parts1 = ip1.split('.')
            parts2 = ip2.split('.')
            if len(parts1) == 4 and len(parts2) == 4:
                return parts1[:2] == parts2[:2]  # Changed from [:3] to [:2] for /16 subnet
            return False

        if not is_same_network(student_ip, admin_ip):
            # Check if both are localhost variants (e.g., ::1 vs 127.0.0.1) - Basic check
            if not (student_ip in ['127.0.0.1', '::1'] and admin_ip in ['127.0.0.1', '::1']):
                print(f"DEBUG: Access Denied. IPs do not match subnet.")
                return f"Access Denied. You must be on the same network (Wi-Fi) as the class. (Admin: {admin_ip}, You: {student_ip})", 403

    if request.method == "POST":
        # GPS Check
        if session_row["latitude"] and session_row["longitude"]:
            try:
                student_lat = float(request.form.get("latitude"))
                student_lon = float(request.form.get("longitude"))
                admin_lat = float(session_row["latitude"])
                admin_lon = float(session_row["longitude"])
                
                distance = haversine(admin_lat, admin_lon, student_lat, student_lon)
                if distance > session_row["radius"]:
                    flash(f"You are too far from the class! Distance: {int(distance)}m (Max: {session_row['radius']}m)")
                    return render_template("student_attend.html", class_name=session_row["class_name"], require_gps=True)
            except (ValueError, TypeError):
                flash("Could not get your location. Please allow GPS access.")
                return render_template("student_attend.html", class_name=session_row["class_name"], require_gps=True)

        # Use logged in student details
        roll_no = login_session["student_roll"]
        name = login_session["student_name"]
        student_id = login_session["student_id"]

        # Network type check (if session restricts to a network type like 'cellular')
        if session_row['allowed_network']:
            # read connection type provided by the client
            client_conn = request.form.get('connection_type') or ''
            if session_row['allowed_network'] == 'cellular' and client_conn != 'cellular':
                flash('Access Denied. This session accepts only mobile (cellular) network connections.')
                return render_template("student_attend.html", class_name=session_row["class_name"], require_gps=bool(session_row["latitude"]))

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # insert attendance (ignore duplicate)
        try:
            db.execute(
                "INSERT INTO attendance (session_id, student_id, timestamp) VALUES (?, ?, ?)",
                (session_row["id"], student_id, timestamp),
            )
            db.commit()
            
            # Emit real-time event
            socketio.emit('new_attendance', {
                'roll_no': roll_no,
                'name': name,
                'timestamp': timestamp,
                'session_id': session_row["id"]
            })
            
            # Send Email Notification
            try:
                # Get student email
                stud_user = db.execute("SELECT email FROM student_users WHERE roll_no = ?", (roll_no,)).fetchone()
                if stud_user and stud_user['email']:
                    msg = Message("Attendance Marked", recipients=[stud_user['email']])
                    msg.body = f"Hello {name},\n\nYour attendance for {session_row['class_name']} has been marked successfully at {timestamp}.\n\nRegards,\nAttendance System"
                    mail.send(msg)
            except Exception as e:
                print(f"Email failed: {e}")
            
            return render_template("success.html", class_name=session_row["class_name"], timestamp=timestamp)
        except sqlite3.IntegrityError:
            # already marked
            return render_template("success.html", class_name=session_row["class_name"], timestamp=timestamp, already=True)

    require_gps = True if session_row["latitude"] else False
    # Pass logged-in student info and session GPS details
    student_name = login_session.get("student_name")
    student_roll = login_session.get("student_roll")
    
    return render_template("student_attend.html", 
                           class_name=session_row["class_name"], 
                           require_gps=require_gps, 
                           student_name=student_name, 
                           student_roll=student_roll,
                           admin_lat=session_row["latitude"],
                           admin_lon=session_row["longitude"],
                           radius=session_row["radius"] if session_row["radius"] else 12)


# ---------- Student Auth Routes ----------

@app.route("/admin/add_student", methods=["GET", "POST"])
@login_required # Now allows Teachers too
def add_student():
    if request.method == "POST":
        name = request.form.get("name")
        roll_no = request.form.get("roll_no")
        email = request.form.get("email")
        password = request.form.get("password")
        
        db = get_db()
        try:
            db.execute(
                "INSERT INTO student_users (name, roll_no, email, password) VALUES (?, ?, ?, ?)",
                (name, roll_no, email, password)
            )
            db.execute(
                "INSERT OR IGNORE INTO students (roll_no, name) VALUES (?, ?)",
                (roll_no, name)
            )
            db.commit()
            flash("Student added successfully!")
            return redirect(url_for("add_student"))
        except sqlite3.IntegrityError:
            flash("Roll No or Email already exists!")
            
    return render_template("add_student.html")


@app.route("/admin/manage_students")
@login_required
def manage_students():
    db = get_db()
    students = db.execute("SELECT * FROM student_users ORDER BY roll_no").fetchall()
    return render_template("manage_students.html", students=students)


@app.route("/admin/edit_student/<int:student_id>", methods=["GET", "POST"])
@login_required
def edit_student(student_id):
    db = get_db()
    if request.method == "POST":
        name = request.form.get("name")
        roll_no = request.form.get("roll_no")
        email = request.form.get("email")
        
        try:
            db.execute(
                "UPDATE student_users SET name = ?, roll_no = ?, email = ? WHERE id = ?",
                (name, roll_no, email, student_id)
            )
            # Also update the basic 'students' table reference
            db.execute(
                "UPDATE students SET name = ?, roll_no = ? WHERE roll_no = (SELECT roll_no FROM student_users WHERE id = ?)",
                (name, roll_no, student_id)
            )
            db.commit()
            flash("Student updated successfully!")
            return redirect(url_for("manage_students"))
        except sqlite3.IntegrityError:
            flash("Roll No or Email already exists!")
            
    student = db.execute("SELECT * FROM student_users WHERE id = ?", (student_id,)).fetchone()
    if not student:
        flash("Student not found")
        return redirect(url_for("manage_students"))
        
    return render_template("edit_student.html", student=student)


@app.route("/admin/delete_student/<int:student_id>", methods=["POST"])
@login_required
def delete_student(student_id):
    db = get_db()
    # Get roll_no first to delete from both tables
    student = db.execute("SELECT roll_no FROM student_users WHERE id = ?", (student_id,)).fetchone()
    if student:
        roll_no = student['roll_no']
        db.execute("DELETE FROM student_users WHERE id = ?", (student_id,))
        db.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
        db.commit()
        flash("Student deleted successfully!")
    else:
        flash("Student not found")
    return redirect(url_for("manage_students"))

@app.route("/student/login", methods=["GET", "POST"])
def student_login():
    if request.method == "POST":
        # Quick login (from QR): only roll number required
        quick_roll = request.form.get("quick_roll")
        if quick_roll:
            db = get_db()
            student = db.execute("SELECT * FROM student_users WHERE roll_no = ?", (quick_roll,)).fetchone()
            if student:
                # set session using student_users record
                login_session["student_name"] = student["name"]
                login_session["student_roll"] = student["roll_no"]
                # sync student_id with students table for attendance FK
                stud_record = db.execute("SELECT id FROM students WHERE roll_no = ?", (student["roll_no"],)).fetchone()
                if stud_record:
                    login_session["student_id"] = stud_record["id"]
                else:
                    # ensure students table has the record
                    db.execute("INSERT OR IGNORE INTO students (roll_no, name) VALUES (?, ?)", (student["roll_no"], student["name"]))
                    db.commit()
                    stud_record = db.execute("SELECT id FROM students WHERE roll_no = ?", (student["roll_no"],)).fetchone()
                    login_session["student_id"] = stud_record["id"]

                # Prefer `next` from POST form (included as hidden input), fall back to querystring
                next_url = request.form.get("next") or request.args.get("next")
                return redirect(next_url or url_for("index"))
            else:
                flash("Roll number not registered. Please register first.")
        else:
            # Regular login with roll_no + password
            roll_no = request.form.get("roll_no")
            password = request.form.get("password")
            db = get_db()
            student = db.execute("SELECT * FROM student_users WHERE roll_no = ? AND password = ?", (roll_no, password)).fetchone()
            if student:
                login_session["student_id"] = student["id"]
                login_session["student_name"] = student["name"]
                login_session["student_roll"] = student["roll_no"]
                # Sync with students table ID for attendance foreign key
                stud_record = db.execute("SELECT id FROM students WHERE roll_no = ?", (student["roll_no"],)).fetchone()
                if stud_record:
                    login_session["student_id"] = stud_record["id"] # Use the ID from 'students' table for attendance
                # Prefer `next` from POST form (included as hidden input), fall back to querystring
                next_url = request.form.get("next") or request.args.get("next")
                return redirect(next_url or url_for("index"))
            else:
                flash("Invalid credentials")
            
    return render_template("student_login.html")

@app.route("/student/logout")
def student_logout():
    login_session.pop("student_id", None)
    login_session.pop("student_name", None)
    login_session.pop("student_roll", None)
    return redirect(url_for("index"))


@app.route("/admin/reports")
@login_required
def admin_reports():
    db = get_db()
    
    # Filters
    course = request.args.get("course", "")
    year = request.args.get("year", "")
    division = request.args.get("division", "")
    date = request.args.get("date", "")

    query = """
        SELECT s.*, COUNT(a.id) as student_count 
        FROM sessions s 
        LEFT JOIN attendance a ON s.id = a.session_id 
        WHERE 1=1
    """
    params = []

    if course:
        query += " AND s.course = ?"
        params.append(course)
    if year:
        query += " AND s.year = ?"
        params.append(year)
    if division:
        query += " AND s.division = ?"
        params.append(division)
    if date:
        query += " AND s.session_date LIKE ?"
        params.append(f"{date}%")

    query += " GROUP BY s.id ORDER BY s.session_date DESC"

    sessions = db.execute(query, params).fetchall()
    return render_template("reports.html", sessions=sessions)

@app.route("/admin/analytics")
@login_required
def analytics():
    db = get_db()
    
    # 1. Attendance by Course (Pie Chart)
    course_stats = db.execute("""
        SELECT s.course, COUNT(a.id) as count 
        FROM sessions s 
        JOIN attendance a ON s.id = a.session_id 
        WHERE s.course IS NOT NULL 
        GROUP BY s.course
    """).fetchall()
    
    # 2. Attendance Trend (Last 7 Days) (Line Chart)
    # This is a bit complex in SQLite, simplifying to just sessions per day for now
    daily_stats = db.execute("""
        SELECT SUBSTR(s.session_date, 1, 10) as date, COUNT(a.id) as count
        FROM sessions s
        JOIN attendance a ON s.id = a.session_id
        GROUP BY date
        ORDER BY date DESC
        LIMIT 7
    """).fetchall()
    
    # 3. Top Students (Bar Chart)
    top_students = db.execute("""
        SELECT st.name, COUNT(a.id) as count
        FROM attendance a
        JOIN students st ON a.student_id = st.id
        GROUP BY st.id
        ORDER BY count DESC
        LIMIT 5
    """).fetchall()
    
    return render_template("analytics.html", 
                           course_labels=[row['course'] for row in course_stats],
                           course_data=[row['count'] for row in course_stats],
                           daily_labels=[row['date'] for row in daily_stats][::-1],
                           daily_data=[row['count'] for row in daily_stats][::-1],
                           student_labels=[row['name'] for row in top_students],
                           student_data=[row['count'] for row in top_students])


@app.route("/admin/session/<int:session_id>")
@login_required
def view_session_report(session_id):
    db = get_db()
    session_row = db.execute("SELECT * FROM sessions WHERE id = ?", (session_id,)).fetchone()
    if not session_row:
        return "Session not found", 404

    attendance = db.execute("""
        SELECT s.roll_no, s.name, a.timestamp 
        FROM attendance a 
        JOIN students s ON a.student_id = s.id 
        WHERE a.session_id = ?
        ORDER BY s.roll_no
    """, (session_id,)).fetchall()

    return render_template("session_details.html", session_data=session_row, attendance=attendance)


@app.route("/admin/session/<int:session_id>/csv")
@login_required
def download_report(session_id):
    db = get_db()
    # Verify session exists
    session_row = db.execute("SELECT * FROM sessions WHERE id = ?", (session_id,)).fetchone()
    if not session_row:
        return "Session not found", 404

    # Get attendance
    attendance = db.execute("""
        SELECT s.roll_no, s.name, a.timestamp 
        FROM attendance a 
        JOIN students s ON a.student_id = s.id 
        WHERE a.session_id = ?
        ORDER BY s.roll_no
    """, (session_id,)).fetchall()

    # Generate Excel (.xlsx)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Attendance"
    
    # Headers
    headers = ["Roll No", "Name", "Time"]
    ws.append(headers)
    
    # Style Headers
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center")
        
    # Data
    for row in attendance:
        ws.append([row["roll_no"], row["name"], row["timestamp"]])
        
    # Auto-width columns
    for col in ws.columns:
        max_length = 0
        column = col[0].column_letter
        for cell in col:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = (max_length + 2)
        ws.column_dimensions[column].width = adjusted_width

    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    
    return send_file(
        output,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True,
        download_name=f"attendance_{session_row['class_name']}_{session_row['session_date']}.xlsx"
    )


# Ensure DB is created when running with Gunicorn
with app.app_context():
    setup()

if __name__ == "__main__":
    # host='0.0.0.0' so others on hotspot can access
    socketio.run(app, host="0.0.0.0", port=5000, debug=True, allow_unsafe_werkzeug=True)
