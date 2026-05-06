
def create_brief_document():
    content = []
    
    # Title
    content.append("Smart Attendance System - Brief Project Summary")
    content.append("=" * 50)
    content.append("")

    # 1. Introduction & Scope
    content.append("1. Introduction & Scope")
    content.append("-" * 20)
    content.append("Limit of Current Systems: Manual/Biometric systems are slow, costly, and unhygienic.")
    content.append("Proposed Solution: reliable, contactless QR-based attendance using student smartphones.")
    content.append("Key Features:")
    content.append("  - Admin Dashboard: Session management & reporting.")
    content.append("  - Student Portal: QR scanning & attendance history.")
    content.append("  - Security: GPS location checks & Network (IP) restrictions.")
    content.append("")

    # 2. Tech Stack (Brief)
    content.append("2. Technology Stack")
    content.append("-" * 20)
    content.append("  - OS: Cross-platform (Windows/Linux)")
    content.append("  - Backend: Python Flask")
    content.append("  - Database: SQLite")
    content.append("  - Frontend: HTML/CSS/JavaScript (Jinja2)")
    content.append("")
    
    # 3. System Design
    content.append("3. System Design Highlights")
    content.append("-" * 20)
    content.append("  - Actors: Admins (Teachers) and Students.")
    content.append("  - Flow: Admin starts session -> QR generated -> Student scans -> Validates Loc/IP -> Marked.")
    content.append("  - Data Model: Users, Sessions, Attendance (linked via IDs).")
    content.append("")

    # 4. Coding & Logic
    content.append("4. Key Logic (Snippets)")
    content.append("-" * 20)
    content.append("  - GPS Validation: Haversine formula calculates distance between Admin and Student.")
    content.append("  - Session Token: Unique, secure token for each class session.")
    content.append("  - Exports: Uses openpyxl to generate Excel attendance sheets.")
    content.append("")

    # 5. Testing Summary
    content.append("5. Verification")
    content.append("-" * 20)
    content.append("  - Auth: Verified secure login for all roles.")
    content.append("  - Location: Verified rejection of attendance outside set radius.")
    content.append("  - Data: Verified correct storage and export of attendance records.")
    content.append("")
    
    # 6. How to Run (Quick Start)
    content.append("6. Quick Start Guide")
    content.append("-" * 20)
    content.append("  1. Install Python & Dependencies: `pip install -r requirements.txt`")
    content.append("  2. Start Server: `python app.py`")
    content.append("  3. Access: `http://localhost:5000`")
    content.append("")

    content.append("Conclusion: The system efficiently automates attendance, ensuring accuracy and saving time.")
    
    filename = 'Project_Report_Brief.txt'
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("\n".join(content))
    
    print(f"Document saved as {filename}")

if __name__ == "__main__":
    create_brief_document()
