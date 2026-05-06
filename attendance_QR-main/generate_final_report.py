
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
import os

def add_heading(doc, text, level):
    h = doc.add_heading(text, level=level)
    h.style.font.color.rgb = RGBColor(0, 0, 0)
    return h

def add_section_break(doc):
    doc.add_page_break()

def read_file_content(filepath):
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    return "File not found."

def create_final_report():
    doc = Document()
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)

    # TITLE PAGE
    for _ in range(5): doc.add_paragraph()
    title = doc.add_paragraph('SMART ATTENDANCE SYSTEM\n(Preventing Proxy Attendance via GPS)')
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.style = doc.styles['Title']
    for _ in range(2): doc.add_paragraph()
    p = doc.add_paragraph('PROJECT REPORT')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_section_break(doc)

    # TABLE OF CONTENTS
    doc.add_heading('TABLE OF CONTENTS', 0)
    chapters = [
        "1. INTRODUCTION",
        "2. PROPOSED SYSTEM",
        "3. ANALYSIS AND DESIGN",
        "4. CODING",
        "5. TESTING",
        "6. LIMITATIONS OF PROPOSED SYSTEM",
        "7. PROPOSED ENHANCEMENT",
        "8. CONCLUSION",
        "9. BIBLIOGRAPHY",
        "10. USER MANUAL"
    ]
    for chap in chapters: doc.add_paragraph(chap)
    add_section_break(doc)

    # 1. INTRODUCTION
    add_heading(doc, '1. INTRODUCTION', 1)
    
    add_heading(doc, '1.1 Existing System and Need For System', 2)
    doc.add_paragraph("The existing attendance system in most institutions is manual, involving calling out names or signing attendance sheets. This process is:")
    doc.add_paragraph("- Time-consuming (5-10 minutes per lecture).")
    doc.add_paragraph("- Prone to human error.")
    doc.add_paragraph("- Vulnerable to Proxy Attendance (students signing for friends/bunking).")
    doc.add_paragraph("There is a strong need for an automated system that validates physical presence to ensure academic integrity.")

    add_heading(doc, '1.2 Scope of System', 2)
    doc.add_paragraph("The scope of this project is to develop a web-based Geofenced Smart Attendance System. It targets:")
    doc.add_paragraph("- Administrators (Teachers): To create sessions and track records.")
    doc.add_paragraph("- Students: To mark attendance using smartphones.")
    doc.add_paragraph("The system is designed for Intranet/Local Wi-Fi deployment within a campus environment.")

    add_heading(doc, '1.3 Operating Environment', 2)
    doc.add_paragraph("Hardware:")
    doc.add_paragraph("- Server: PC/Laptop (Intel i3+, 4GB RAM).")
    doc.add_paragraph("- Client: Smartphone (Android/iOS) with GPS and Camera.")
    doc.add_paragraph("\nSoftware:")
    doc.add_paragraph("- OS: Windows 10/11 or Ubuntu Linux.")
    doc.add_paragraph("- Database: SQLite (RDBMS).")
    doc.add_paragraph("- Backend: Python (Flask).")
    doc.add_paragraph("- Frontend: HTML, CSS, JavaScript.")

    add_heading(doc, '1.4 Brief Description of Technology Used', 2)
    doc.add_paragraph("Operating System: Windows 10/11.")
    doc.add_paragraph("RDBMS: SQLite (Lightweight, Serverless SQL database).")
    doc.add_paragraph("Language: Python 3.x (Scripting), SQL (Queries).")
    add_section_break(doc)

    # 2. PROPOSED SYSTEM
    add_heading(doc, '2. PROPOSED SYSTEM', 1)

    add_heading(doc, '2.1 Study of Similar Systems', 2)
    doc.add_paragraph("A comparative analysis reveals:")
    doc.add_paragraph("1. RFID: Prone to buddy punching (card swapping). Hardware cost is medium.")
    doc.add_paragraph("2. Biometric (Fingerprint): High hardware maintenance, hygiene concerns, queue formation.")
    doc.add_paragraph("3. Bluetooth Low Energy (BLE) Beacons: High installation cost ($20/beacon per room).")
    doc.add_paragraph("4. Our Solution (QR + GPS): Uses existing infrastructure (Projector + Student Phone). Zero hardware cost. High Security.")

    add_heading(doc, '2.2 Feasibility Study', 2)
    doc.add_paragraph("Technical: The solution leverages standard Web APIs (navigator.geolocation) supported by 99% of mobile browsers.")
    doc.add_paragraph("Economic: Development costs are zero (FOSS stack). Deployment needs only a basic PC.")
    doc.add_paragraph("Operational: Interface mimics standard web logins. Learning curve is negligible.")

    add_heading(doc, '2.3 Objectives of Proposed System', 2)
    doc.add_paragraph("1. Eliminate 'Proxy Attendance': enforce 12-meter radius Geofencing.")
    doc.add_paragraph("2. Reduce Administrative Burden: Automate attendance compilation into Excel.")
    doc.add_paragraph("3. Secure Sessions: Implement cryptographic token rotation (Dynamic QR).")

    add_heading(doc, '2.4 Users of System', 2)
    doc.add_paragraph("- Administrator (Faculty): Has rights to create sessions, manage students, view analytics.")
    doc.add_paragraph("- Student: Has restricted rights to view their own profile and mark attendance.")
    add_section_break(doc)

    # 3. ANALYSIS AND DESIGN
    add_heading(doc, '3. ANALYSIS AND DESIGN', 1)

    add_heading(doc, '3.1 System Requirements', 2)
    doc.add_paragraph("Functional: Secure session-based login, Real-time Validation (12m), One-click Report Export.")
    doc.add_paragraph("Non-Functional: Scalability (100+ users), Reliability (99.9% uptime).")

    add_heading(doc, '3.2 Entity Relationship Diagram (ERD)', 2)
    doc.add_paragraph("- Student (1) <---> (N) Attendance: One student, many records.")
    doc.add_paragraph("- Session (1) <---> (N) Attendance: One session, many records.")
    # Insert ERD Image
    erd_path = r"C:\\Users\\user\\.gemini\\antigravity\\brain\\09877a54-e720-41ec-8876-6bb375b8c26a\\entity_relationship_diagram_1765723195079.png"
    if os.path.exists(erd_path):
        doc.add_picture(erd_path, width=Inches(6))
        doc.add_paragraph("Fig 3.2: ER Diagram").alignment = WD_ALIGN_PARAGRAPH.CENTER

    add_heading(doc, '3.3 Use Case Diagram', 2)
    doc.add_paragraph("Actors: Student, Admin. Core Cases: 'Mark Attendance', 'Manage Session'.")
    # Insert Use Case Image
    uc_path = r"C:\\Users\\user\\.gemini\\antigravity\\brain\\09877a54-e720-41ec-8876-6bb375b8c26a\\use_case_diagram_1765723218686.png"
    if os.path.exists(uc_path):
        doc.add_picture(uc_path, width=Inches(6))
        doc.add_paragraph("Fig 3.3: Use Case Diagram").alignment = WD_ALIGN_PARAGRAPH.CENTER

    add_heading(doc, '3.4 Class Diagram', 2)
    doc.add_paragraph("Classes: User (Base), Student/Admin (Derived), SessionManager.")
    # Insert Class Image
    cd_path = r"C:\\Users\\user\\.gemini\\antigravity\\brain\\09877a54-e720-41ec-8876-6bb375b8c26a\\class_diagram_1765723355762.png"
    if os.path.exists(cd_path):
        doc.add_picture(cd_path, width=Inches(6))
        doc.add_paragraph("Fig 3.4: Class Diagram").alignment = WD_ALIGN_PARAGRAPH.CENTER

    add_heading(doc, '3.5 Activity Diagram', 2)
    doc.add_paragraph("Flow logic of attendance marking process.")
    # Insert Activity Image
    ad_path = r"C:\\Users\\user\\.gemini\\antigravity\\brain\\09877a54-e720-41ec-8876-6bb375b8c26a\\activity_diagram_1765724182837.png"
    if os.path.exists(ad_path):
        doc.add_picture(ad_path, width=Inches(6))
        doc.add_paragraph("Fig 3.5: Activity Diagram").alignment = WD_ALIGN_PARAGRAPH.CENTER

    add_heading(doc, '3.6 Deployment Diagram', 2)
    doc.add_paragraph("Client-Server architecture diagram.")
    # Using Arch diagram here as Deployment
    arch_path = r"C:\\Users\\user\\.gemini\\antigravity\\brain\\09877a54-e720-41ec-8876-6bb375b8c26a\\system_architecture_diagram_1765723173853.png"
    if os.path.exists(arch_path):
        doc.add_picture(arch_path, width=Inches(6))
        doc.add_paragraph("Fig 3.6: Deployment/Architecture Diagram").alignment = WD_ALIGN_PARAGRAPH.CENTER

    add_heading(doc, '3.7 Sequence Diagram', 2)
    doc.add_paragraph("Sequence of messages between Browser, Server, and DB.")
    seq_path = r"C:\\Users\\user\\.gemini\\antigravity\\brain\\09877a54-e720-41ec-8876-6bb375b8c26a\\sequence_diagram_1765724205682.png"
    if os.path.exists(seq_path):
        doc.add_picture(seq_path, width=Inches(6))
        doc.add_paragraph("Fig 3.7: Sequence Diagram").alignment = WD_ALIGN_PARAGRAPH.CENTER
        
    add_heading(doc, '3.8 Sample Input and Output Screens', 2)
    doc.add_paragraph("1. Login Screen (Input: Username/Password).")
    doc.add_paragraph("2. Admin Dashboard (Output: Active Session, QR Code).")
    doc.add_paragraph("3. Student Attendance (Input: GPS Permission; Output: Success/Failure Message).")
    add_section_break(doc)

    # 4. CODING
    add_heading(doc, '4. CODING', 1)
    add_heading(doc, '4.1 Coding Snippets', 2)
    
    doc.add_paragraph("Core Logic: Haversine Distance (Python)")
    doc.add_paragraph("def haversine(lat1, lon1, lat2, lon2):\n    R = 6371000\n    # ...calculation...\n    return d")
    doc.add_paragraph("\nDatabase Schema (SQL)")
    doc.add_paragraph("CREATE TABLE sessions (id, token, radius, latitude, longitude, ...);")
    add_section_break(doc)

    # 5. TESTING
    add_heading(doc, '5. TESTING', 1)
    add_heading(doc, '5.1 Test Cases', 2)
    
    table = doc.add_table(rows=1, cols=4)
    table.style = 'Table Grid'
    headers = ["ID", "Test Case", "Expected Result", "Status"]
    for i, h in enumerate(headers): table.cell(0, i).text = h
    
    cases = [
        ("1", "Valid Login", "Dashboard Opens", "Pass"),
        ("2", "GPS In Range (10m)", "Attendance Marked", "Pass"),
        ("3", "GPS Out Range (50m)", "Error: Too Far", "Pass"),
        ("4", "Proxy Attempt", "Link Expired/Location Fail", "Pass")
    ]
    for row_data in cases:
        row = table.add_row()
        for i, val in enumerate(row_data): row.cells[i].text = val
    add_section_break(doc)

    # 6. LIMITATIONS
    add_heading(doc, '6. LIMITATIONS OF PROPOSED SYSTEM', 1)
    doc.add_paragraph("1. Requires active internet/network connection.")
    doc.add_paragraph("2. GPS accuracy depends on hardware (poor signal indoors).")
    doc.add_paragraph("3. Battery usage due to high-accuracy GPS.")
    add_section_break(doc)

    # 7. ENHANCEMENT
    add_heading(doc, '7. PROPOSED ENHANCEMENT', 1)
    doc.add_paragraph("1. Offline Mode: Store data locally and sync later.")
    doc.add_paragraph("2. Face Recognition: Add camera capture for 2-factor auth.")
    doc.add_paragraph("3. Native App: Better sensor access.")
    add_section_break(doc)

    # 8. CONCLUSION
    add_heading(doc, '8. CONCLUSION', 1)
    doc.add_paragraph("The system successfully implements a secure, location-aware attendance solution. The introduction of specific 12m Geofencing solves the 'Hallway Proxy' issue effectively.")
    add_section_break(doc)

    # 9. BIBLIOGRAPHY
    add_heading(doc, '9. BIBLIOGRAPHY', 1)
    doc.add_paragraph("1. Flask Documentation (flask.palletsprojects.com)")
    doc.add_paragraph("2. W3C Geolocation API (w3.org)")
    doc.add_paragraph("3. Google Maps API / Haversine Formula references.")
    add_section_break(doc)

    # 10. USER MANUAL
    add_heading(doc, '10. USER MANUAL', 1)
    doc.add_heading("For Admin:", 3)
    doc.add_paragraph("1. Open URL /admin/login.")
    doc.add_paragraph("2. Login with credentials.")
    doc.add_paragraph("3. Select Class details and Set Radius (12m).")
    doc.add_paragraph("4. Click Start Session.")
    doc.add_paragraph("5. Ask students to scan QR.")
    doc.add_heading("For Student:", 3)
    doc.add_paragraph("1. Connect to Wi-Fi.")
    doc.add_paragraph("2. Scan QR Code.")
    doc.add_paragraph("3. Allow Location Access when prompted.")
    doc.add_paragraph("4. Click 'Mark Present'.")

    filename = 'Final_Project_Report.docx'
    doc.save(filename)
    print(f"Report Generated: {filename}")

if __name__ == "__main__":
    create_final_report()
