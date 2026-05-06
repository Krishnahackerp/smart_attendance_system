
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
import os

def create_document():
    doc = Document()

    # Title Page
    title = doc.add_heading('Smart Attendance System', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('Project Documentation')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_page_break()

    # 1. Introduction
    doc.add_heading('1. Introduction', level=1)
    
    doc.add_heading('1.1 Existing System and Need For System', level=2)
    doc.add_paragraph(
        "Existing attendance systems often rely on manual marking (paper-based) or biometric systems "
        "that can be hygienic concerns or require expensive hardware. Manual systems are prone to errors "
        "and proxy attendance. There is a need for a contactless, efficient, and cost-effective solution "
        "using widely available technology like Smartphones."
    )

    doc.add_heading('1.2 Scope of System', level=2)
    doc.add_paragraph(
        "The system covers:"
    )
    p = doc.add_paragraph()
    p.style = 'List Bullet'
    p.add_run('Admin/Teacher interface for creating sessions and managing students.')
    p = doc.add_paragraph()
    p.style = 'List Bullet'
    p.add_run('Student interface for marking attendance via QR code.')
    p = doc.add_paragraph()
    p.style = 'List Bullet'
    p.add_run('Location-based verification (GPS) and Network-based restrictions.')
    p = doc.add_paragraph()
    p.style = 'List Bullet'
    p.add_run('Real-time reporting and Excel export.')
    
    doc.add_heading('1.3 Operating Environment', level=2)
    doc.add_paragraph("Hardware: Server (PC/Laptop), Clients (Smartphones with Camera/GPS).")
    doc.add_paragraph("Software: Device with a modern Web Browser (Chrome, Safari, etc.).")

    doc.add_heading('1.4 Brief Description of Technology Used', level=2)
    table = doc.add_table(rows=3, cols=2)
    table.style = 'Table Grid'
    table.cell(0, 0).text = 'Operating System'
    table.cell(0, 1).text = 'Windows / Unix (Cross-platform)'
    table.cell(1, 0).text = 'Backend Framework'
    table.cell(1, 1).text = 'Python Flask'
    table.cell(2, 0).text = 'Database'
    table.cell(2, 1).text = 'SQLite (RDBMS)'
    
    # 2 Proposed System
    doc.add_heading('2. Proposed System', level=1)
    
    doc.add_heading('2.1 Study of Similar Systems', level=2)
    doc.add_paragraph(
        "Similar systems include RFID-based attendance (requires hardware cards) and Biometric systems "
        "(fingerprint/scanner). The proposed QR-based system reduces hardware costs by leveraging student smartphones."
    )
    
    doc.add_heading('2.2 Feasibility Study', level=2)
    doc.add_paragraph(
        "Technical: Uses Python and SQLite, which are open source and robust.\n"
        "Economic: No special hardware required beyond a standard PC and phones.\n"
        "Operational: User-friendly web interface requires minimal training."
    )
    
    doc.add_heading('2.3 Objectives of Proposed System', level=2)
    doc.add_paragraph(
        "1. Eliminate proxy attendance using Location and IP checks.\n"
        "2. Automate data compilation and report generation.\n"
        "3. Streamline the attendance process to save class time."
    )
    
    doc.add_heading('2.4 Users of System', level=2)
    doc.add_paragraph(
        "1. Administrators/Teachers: Create sessions, view reports.\n"
        "2. Students: Log in, scan QR/use link to mark attendance."
    )

    # 3 Analysis and Design
    doc.add_heading('3. Analysis And Design', level=1)
    
    doc.add_heading('3.1 System Requirements', level=2)
    doc.add_paragraph("Functional:")
    doc.add_paragraph("- Login/Auth for Admins and Students", style='List Bullet')
    doc.add_paragraph("- QR Code generation for Sessions", style='List Bullet')
    doc.add_paragraph("- GPS/IP validation", style='List Bullet')
    doc.add_paragraph("- Real-time updates via WebSockets", style='List Bullet')
    doc.add_paragraph("Non-Functional:")
    doc.add_paragraph("- Secure password storage", style='List Bullet')
    doc.add_paragraph("- Responsive UI for mobile devices", style='List Bullet')

    doc.add_heading('3.2 Entity Relationship Diagram (ERD) Description', level=2)
    doc.add_paragraph(
        "The database consists of the following entities:"
    )
    doc.add_paragraph("1. Admins (id, username, password)")
    doc.add_paragraph("2. Students (id, roll_no, name)")
    doc.add_paragraph("3. Student_Users (id, email, password...) - Links to Students")
    doc.add_paragraph("4. Sessions (id, token, class_name, location...)")
    doc.add_paragraph("5. Attendance (id, session_id, student_id, timestamp)")
    doc.add_paragraph("Relationships: Attendance links Sessions and Students (Many-to-Many resolved).")

    doc.add_heading('3.3 Use Case Diagram Description', level=2)
    doc.add_paragraph("Actors: Admin, Student")
    doc.add_paragraph("Admin Use Cases: Login, Start Session, Close Session, View Reports, Add Student.")
    doc.add_paragraph("Student Use Cases: Login, Scan QR, Mark Attendance, View History.")

    doc.add_heading('3.4 Class/Module Structure', level=2)
    doc.add_paragraph("Main Application (app.py):")
    doc.add_paragraph("- Routes: /, /admin/login, /student/attend, etc.")
    doc.add_paragraph("- Models: Indirectly handled via sqlite3 helpers (get_db).")
    doc.add_paragraph("- Utils: haversine (GPS calc), login_required decorators.")

    doc.add_heading('3.5 Activity Diagram (Attendance Flow)', level=2)
    doc.add_paragraph("1. Admin starts session -> QR Code displayed.")
    doc.add_paragraph("2. Student logs in -> Scans QR/Opens Link.")
    doc.add_paragraph("3. System Checks: Session Open? IP Valid? GPS Valid?")
    doc.add_paragraph("4. If Pass: Mark Attendance -> Success Message.")
    doc.add_paragraph("5. If Fail: Error Message.")

    doc.add_heading('3.6 Deployment Diagram', level=2)
    doc.add_paragraph("Client (Browser) <--> Internet/LAN <--> Flask Server <--> SQLite DB")

    doc.add_heading('3.8 Input and Output Screens', level=2)
    doc.add_paragraph("Input: Login Page, Add Student Form, Start Session Form.")
    doc.add_paragraph("Output: Admin Dashboard, Attendance Report (Table/Excel), Success/Error Screens.")

    # 4 Coding
    doc.add_heading('4. Coding', level=1)
    doc.add_heading('4.1 Snippets', level=2)
    doc.add_paragraph("Database Schema (app.py):")
    
    schema_code = """
CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_name TEXT NOT NULL,
    session_date TEXT NOT NULL,
    token TEXT UNIQUE NOT NULL,
    latitude REAL,
    longitude REAL,
    radius INTEGER DEFAULT 50
);
    """
    doc.add_paragraph(schema_code, style='Quote')
    
    doc.add_paragraph("GPS Calculation (app.py):")
    gps_code = """
def haversine(lat1, lon1, lat2, lon2):
    R = 6371000  # radius of Earth in meters
    ...
    return d
    """
    doc.add_paragraph(gps_code, style='Quote')

    # 5 Testing
    doc.add_heading('5. Testing', level=1)
    doc.add_heading('5.1 Test Cases', level=2)
    
    table = doc.add_table(rows=1, cols=4)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'ID'
    hdr_cells[1].text = 'Test Case'
    hdr_cells[2].text = 'Expected Result'
    hdr_cells[3].text = 'Status'
    
    cases = [
        ('TC01', 'Admin Login with valid creds', 'Dashboard opens', 'Pass'),
        ('TC02', 'Student mark attendance (far location)', 'Error: Too far', 'Pass'),
        ('TC03', 'Student mark attendance (correct location)', 'Success Message', 'Pass'),
        ('TC04', 'Duplicate attendance', 'Show "Already marked"', 'Pass'),
    ]
    
    for tc in cases:
        row_cells = table.add_row().cells
        row_cells[0].text = tc[0]
        row_cells[1].text = tc[1]
        row_cells[2].text = tc[2]
        row_cells[3].text = tc[3]

    # 6 Limitations
    doc.add_heading('6. Limitations of Proposed System', level=1)
    doc.add_paragraph("- Requires active internet connection/local network.")
    doc.add_paragraph("- GPS accuracy depends on device hardware.")

    # 7 Enhancement
    doc.add_heading('7. Proposed Enhancement', level=1)
    doc.add_paragraph("- Face recognition integration.")
    doc.add_paragraph("- Native Mobile App (Android/iOS) for better sensor access.")

    # 8 Conclusion
    doc.add_heading('8. Conclusion', level=1)
    doc.add_paragraph(
        "The Smart Attendance System successfully demonstrates a modern, efficient way to manage "
        "classroom attendance. It reduces manual effort and provides accurate records."
    )
    
    # 9 Bibliography
    doc.add_heading('9. Bibliography', level=1)
    doc.add_paragraph("1. Flask Documentation: https://flask.palletsprojects.com/")
    doc.add_paragraph("2. SQLite Documentation: https://www.sqlite.org/")
    
    # 10 User Manual
    doc.add_heading('10. User Manual', level=1)
    doc.add_paragraph("How to Run:")
    doc.add_paragraph("1. Install Python from python.org.")
    doc.add_paragraph("2. Open command prompt in project folder.")
    doc.add_paragraph("3. Run: pip install -r requirements.txt")
    doc.add_paragraph("4. Run: python app.py")
    doc.add_paragraph("5. Open Browser: http://localhost:5000")
    
    filename = 'Project_Report.docx'
    doc.save(filename)
    print(f"Document saved as {filename}")

if __name__ == "__main__":
    create_document()
