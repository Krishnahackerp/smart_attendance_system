
def create_text_document():
    content = []
    
    # Title
    content.append("Smart Attendance System - Project Documentation")
    content.append("=" * 50)
    content.append("")

    # 1. Introduction
    content.append("1. Introduction")
    content.append("-" * 20)
    
    content.append("1.1 Existing System and Need For System")
    content.append("Existing attendance systems often rely on manual marking (paper-based) or biometric systems "
                   "that can be hygienic concerns or require expensive hardware. Manual systems are prone to errors "
                   "and proxy attendance. There is a need for a contactless, efficient, and cost-effective solution "
                   "using widely available technology like Smartphones.")
    content.append("")

    content.append("1.2 Scope of System")
    content.append("The system covers:")
    content.append("  * Admin/Teacher interface for creating sessions and managing students.")
    content.append("  * Student interface for marking attendance via QR code.")
    content.append("  * Location-based verification (GPS) and Network-based restrictions.")
    content.append("  * Real-time reporting and Excel export.")
    content.append("")
    
    content.append("1.3 Operating Environment")
    content.append("  * Hardware: Server (PC/Laptop), Clients (Smartphones with Camera/GPS).")
    content.append("  * Software: Device with a modern Web Browser (Chrome, Safari, etc.).")
    content.append("")

    content.append("1.4 Brief Description of Technology Used")
    content.append("  * Operating System: Windows / Unix (Cross-platform)")
    content.append("  * Backend Framework: Python Flask")
    content.append("  * Database: SQLite (RDBMS)")
    content.append("")
    
    # 2 Proposed System
    content.append("2. Proposed System")
    content.append("-" * 20)
    
    content.append("2.1 Study of Similar Systems")
    content.append("Similar systems include RFID-based attendance (requires hardware cards) and Biometric systems "
                   "(fingerprint/scanner). The proposed QR-based system reduces hardware costs by leveraging student smartphones.")
    content.append("")
    
    content.append("2.2 Feasibility Study")
    content.append("  * Technical: Uses Python and SQLite, which are open source and robust.")
    content.append("  * Economic: No special hardware required beyond a standard PC and phones.")
    content.append("  * Operational: User-friendly web interface requires minimal training.")
    content.append("")
    
    content.append("2.3 Objectives of Proposed System")
    content.append("  1. Eliminate proxy attendance using Location and IP checks.")
    content.append("  2. Automate data compilation and report generation.")
    content.append("  3. Streamline the attendance process to save class time.")
    content.append("")
    
    content.append("2.4 Users of System")
    content.append("  1. Administrators/Teachers: Create sessions, view reports.")
    content.append("  2. Students: Log in, scan QR/use link to mark attendance.")
    content.append("")

    # 3 Analysis and Design
    content.append("3. Analysis And Design")
    content.append("-" * 20)
    
    content.append("3.1 System Requirements")
    content.append("Functional:")
    content.append("  * Login/Auth for Admins and Students")
    content.append("  * QR Code generation for Sessions")
    content.append("  * GPS/IP validation")
    content.append("  * Real-time updates via WebSockets")
    content.append("Non-Functional:")
    content.append("  * Secure password storage")
    content.append("  * Responsive UI for mobile devices")
    content.append("")

    content.append("3.2 Entity Relationship Diagram (ERD) Description")
    content.append("The database consists of the following entities:")
    content.append("  1. Admins (id, username, password)")
    content.append("  2. Students (id, roll_no, name)")
    content.append("  3. Student_Users (id, email, password...) - Links to Students")
    content.append("  4. Sessions (id, token, class_name, location...)")
    content.append("  5. Attendance (id, session_id, student_id, timestamp)")
    content.append("Relationships: Attendance links Sessions and Students (Many-to-Many resolved).")
    content.append("")

    content.append("3.3 Use Case Diagram Description")
    content.append("Actors: Admin, Student")
    content.append("Admin Use Cases: Login, Start Session, Close Session, View Reports, Add Student.")
    content.append("Student Use Cases: Login, Scan QR, Mark Attendance, View History.")
    content.append("")

    content.append("3.4 Class/Module Structure")
    content.append("Main Application (app.py):")
    content.append("  * Routes: /, /admin/login, /student/attend, etc.")
    content.append("  * Models: Indirectly handled via sqlite3 helpers (get_db).")
    content.append("  * Utils: haversine (GPS calc), login_required decorators.")
    content.append("")

    content.append("3.5 Activity Diagram (Attendance Flow)")
    content.append("  1. Admin starts session -> QR Code displayed.")
    content.append("  2. Student logs in -> Scans QR/Opens Link.")
    content.append("  3. System Checks: Session Open? IP Valid? GPS Valid?")
    content.append("  4. If Pass: Mark Attendance -> Success Message.")
    content.append("  5. If Fail: Error Message.")
    content.append("")

    content.append("3.6 Deployment Diagram")
    content.append("Client (Browser) <--> Internet/LAN <--> Flask Server <--> SQLite DB")
    content.append("")

    content.append("3.8 Input and Output Screens")
    content.append("Input: Login Page, Add Student Form, Start Session Form.")
    content.append("Output: Admin Dashboard, Attendance Report (Table/Excel), Success/Error Screens.")
    content.append("")

    # 4 Coding
    content.append("4. Coding Snippets")
    content.append("-" * 20)
    
    content.append("~ Database Schema (app.py) ~")
    content.append("""
CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_name TEXT NOT NULL,
    session_date TEXT NOT NULL,
    token TEXT UNIQUE NOT NULL,
    latitude REAL,
    longitude REAL,
    radius INTEGER DEFAULT 50
);
    """)
    
    content.append("~ GPS Calculation (app.py) ~")
    content.append("""
def haversine(lat1, lon1, lat2, lon2):
    R = 6371000  # radius of Earth in meters
    ...
    return d
    """)
    content.append("")

    # 5 Testing
    content.append("5. Testing Envrionment")
    content.append("-" * 20)
    
    content.append("5.1 Test Cases")
    content.append(f"{'ID':<6} | {'Test Case':<40} | {'Expected Result':<25} | {'Status':<10}")
    content.append("-" * 90)
    content.append(f"{'TC01':<6} | {'Admin Login with valid creds':<40} | {'Dashboard opens':<25} | {'Pass':<10}")
    content.append(f"{'TC02':<6} | {'Student mark attendance (far loc)':<40} | {'Error: Too far':<25} | {'Pass':<10}")
    content.append(f"{'TC03':<6} | {'Student mark attendance (correct)':<40} | {'Success Message':<25} | {'Pass':<10}")
    content.append(f"{'TC04':<6} | {'Duplicate attendance':<40} | {'Show \"Already marked\"':<25} | {'Pass':<10}")
    content.append("")

    # 6 Limitations
    content.append("6. Limitations of Proposed System")
    content.append("-" * 20)
    content.append("  * Requires active internet connection/local network.")
    content.append("  * GPS accuracy depends on device hardware.")
    content.append("")

    # 7 Enhancement
    content.append("7. Proposed Enhancement")
    content.append("-" * 20)
    content.append("  * Face recognition integration.")
    content.append("  * Native Mobile App (Android/iOS) for better sensor access.")
    content.append("")

    # 8 Conclusion
    content.append("8. Conclusion")
    content.append("-" * 20)
    content.append("The Smart Attendance System successfully demonstrates a modern, efficient way to manage "
                   "classroom attendance. It reduces manual effort and provides accurate records.")
    content.append("")
    
    # 9 Bibliography
    content.append("9. Bibliography")
    content.append("-" * 20)
    content.append("  1. Flask Documentation: https://flask.palletsprojects.com/")
    content.append("  2. SQLite Documentation: https://www.sqlite.org/")
    content.append("")
    
    # 10 User Manual
    content.append("10. User Manual")
    content.append("-" * 20)
    content.append("How to Run:")
    content.append("  1. Install Python from python.org.")
    content.append("  2. Open command prompt in project folder.")
    content.append("  3. Run: pip install -r requirements.txt")
    content.append("  4. Run: python app.py")
    content.append("  5. Open Browser: http://localhost:5000")
    
    filename = 'Project_Report.txt'
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("\n".join(content))
    
    print(f"Document saved as {filename}")

if __name__ == "__main__":
    create_text_document()
