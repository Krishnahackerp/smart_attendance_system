"""
Generate Updated UML Diagrams for Smart Attendance System
Includes: Use Case, Sequence, Class, ER, and Activity Diagrams
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Set up output directory
output_dir = r'C:\Users\user\Desktop\SmartAttendance\attendance_QR-main'

def get_font(size):
    """Try to get a nice font, fallback to default"""
    try:
        return ImageFont.truetype("arial.ttf", size)
    except:
        return ImageFont.load_default()

# 1. USE CASE DIAGRAM
def create_use_case_diagram():
    width, height = 1400, 1200
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    title_font = get_font(32)
    header_font = get_font(24)
    text_font = get_font(18)
    
    # Title
    draw.text((width//2 - 200, 30), "Use Case Diagram", fill='black', font=title_font)
    draw.text((width//2 - 250, 70), "Smart Attendance System with QR Code", fill='gray', font=text_font)
    
    # Actors
    actors = [
        ("Admin", 100, 250),
        ("Teacher", 100, 550),
        ("Student", 100, 850)
    ]
    
    for name, x, y in actors:
        # Draw stick figure
        draw.ellipse([x-20, y-40, x+20, y], outline='black', width=2)
        draw.line([x, y, x, y+60], fill='black', width=2)
        draw.line([x, y+20, x-30, y+50], fill='black', width=2)
        draw.line([x, y+20, x+30, y+50], fill='black', width=2)
        draw.line([x, y+60, x-25, y+100], fill='black', width=2)
        draw.line([x, y+60, x+25, y+100], fill='black', width=2)
        draw.text((x-30, y+110), name, fill='black', font=header_font)
    
    # System boundary
    draw.rectangle([300, 150, 1300, 1100], outline='blue', width=3)
    draw.text((750, 170), "Attendance System", fill='blue', font=header_font)
    
    # Use cases for Admin
    admin_cases = [
        "Manage Teachers",
        "Manage Students",
        "View Reports",
        "View Analytics"
    ]
    
    y_offset = 220
    for i, case in enumerate(admin_cases):
        y = y_offset + i * 80
        draw.ellipse([400, y, 700, y+60], outline='green', fill='lightgreen', width=2)
        draw.text((470, y+20), case, fill='black', font=text_font)
        draw.line([150, 300, 400, y+30], fill='black', width=1)
    
    # Use cases for Teacher
    teacher_cases = [
        "Login",
        "Start Session",
        "Close Session",
        "View QR Code",
        "Manage Students",
        "View Reports",
        "View Analytics"
    ]
    
    y_offset = 600
    for i, case in enumerate(teacher_cases):
        y = y_offset + i * 70
        if i < 4:
            x_start, x_end = 800, 1100
        else:
            x_start, x_end = 400, 700
        draw.ellipse([x_start, y, x_end, y+60], outline='orange', fill='lightyellow', width=2)
        case_x = x_start + 70 if len(case) > 12 else x_start + 100
        draw.text((case_x, y+20), case, fill='black', font=text_font)
        draw.line([150, 600, x_start, y+30], fill='black', width=1)
    
    # Use cases for Student
    student_cases = [
        "Login",
        "Scan QR Code",
        "Mark Attendance"
    ]
    
    y_offset = 850
    for i, case in enumerate(student_cases):
        y = y_offset + i * 80
        draw.ellipse([800, y, 1100, y+60], outline='purple', fill='lavender', width=2)
        draw.text((870, y+20), case, fill='black', font=text_font)
        draw.line([150, 900, 800, y+30], fill='black', width=1)
    
    img.save(os.path.join(output_dir, '03_Use_Case_Diagram.jpg'), 'JPEG', quality=95)
    print(" Use Case Diagram created")

# 2. ENTITY RELATIONSHIP DIAGRAM
def create_er_diagram():
    width, height = 1600, 1000
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    title_font = get_font(32)
    header_font = get_font(20)
    text_font = get_font(16)
    
    # Title
    draw.text((width//2 - 200, 30), "Entity Relationship Diagram", fill='black', font=title_font)
    
    # Entities
    entities = {
        "Admins": (200, 200, ["id (PK)", "username", "password"]),
        "Teachers": (200, 450, ["id (PK)", "name", "email", "password"]),
        "Students": (600, 200, ["id (PK)", "roll_no", "name"]),
        "Student_Users": (600, 450, ["id (PK)", "roll_no", "email", "name", "password"]),
        "Sessions": (1000, 350, ["id (PK)", "class_name", "session_date", "token", "is_open", "course", "year", "division", "subject", "latitude", "longitude", "radius"]),
        "Attendance": (1000, 700, ["id (PK)", "session_id (FK)", "student_id (FK)", "timestamp"])
    }
    
    for name, (x, y, attrs) in entities.items():
        # Entity box
        box_height = 60 + len(attrs) * 25
        draw.rectangle([x, y, x+220, y+box_height], outline='blue', fill='lightblue', width=2)
        draw.text((x+10, y+10), name, fill='black', font=header_font)
        draw.line([x, y+40, x+220, y+40], fill='blue', width=2)
        
        # Attributes
        for i, attr in enumerate(attrs):
            draw.text((x+10, y+45+i*25), attr, fill='black', font=text_font)
    
    # Relationships
    # Sessions -> Attendance (1:N)
    draw.line([1110, 485, 1110, 700], fill='red', width=3)
    draw.text((1120, 580), "1:N", fill='red', font=header_font)
    draw.text((1120, 610), "has", fill='red', font=text_font)
    
    # Students -> Attendance (1:N)
    draw.line([710, 255, 900, 255, 900, 750, 1000, 750], fill='red', width=3)
    draw.text((800, 240), "1:N", fill='red', font=header_font)
    draw.text((800, 265), "marks", fill='red', font=text_font)
    
    img.save(os.path.join(output_dir, '02_ER_Diagram.jpg'), 'JPEG', quality=95)
    print(" ER Diagram created")

# 3. CLASS DIAGRAM
def create_class_diagram():
    width, height = 1600, 1200
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    title_font = get_font(32)
    header_font = get_font(20)
    text_font = get_font(16)
    
    # Title
    draw.text((width//2 - 150, 30), "Class Diagram", fill='black', font=title_font)
    
    # Classes
    classes = {
        "User": (150, 150, ["+ username", "+ password"], ["+ login()", "+ logout()"]),
        "Admin": (150, 400, ["+ id"], ["+ manage_teachers()", "+ manage_students()", "+ view_reports()", "+ view_analytics()"]),
        "Teacher": (500, 400, ["+ id", "+ name", "+ email"], ["+ start_session()", "+ close_session()", "+ view_reports()", "+ view_analytics()", "+ manage_students()"]),
        "Student": (900, 400, ["+ id", "+ roll_no", "+ name", "+ email"], ["+ scan_qr()", "+ mark_attendance()"]),
        "Session": (500, 750, ["+ id", "+ class_name", "+ token", "+ is_open", "+ course", "+ latitude", "+ longitude"], ["+ generate_qr()", "+ validate_location()", "+ check_network()"]),
        "Attendance": (900, 750, ["+ id", "+ session_id", "+ student_id", "+ timestamp"], ["+ record()", "+ verify()"])
    }
    
    for name, (x, y, attributes, methods) in classes.items():
        box_height = 90 + len(attributes) * 22 + len(methods) * 22
        # Class box
        draw.rectangle([x, y, x+280, y+box_height], outline='darkblue', fill='lightcyan', width=2)
        draw.text((x+10, y+10), name, fill='black', font=header_font)
        draw.line([x, y+40, x+280, y+40], fill='darkblue', width=2)
        
        # Attributes
        y_attr = y + 50
        for attr in attributes:
            draw.text((x+10, y_attr), attr, fill='black', font=text_font)
            y_attr += 22
        
        draw.line([x, y_attr, x+280, y_attr], fill='darkblue', width=1)
        
        # Methods
        y_method = y_attr + 10
        for method in methods:
            draw.text((x+10, y_method), method, fill='darkgreen', font=text_font)
            y_method += 22
    
    # Inheritance arrows
    draw.line([290, 285, 290, 400], fill='purple', width=3)  # User -> Admin
    draw.line([640, 285, 640, 400], fill='purple', width=3)  # User -> Teacher
    draw.line([1040, 285, 1040, 400], fill='purple', width=3)  # User -> Student
    
    # Associations
    draw.line([640, 620, 640, 750], fill='orange', width=2)  # Teacher -> Session
    draw.text((650, 680), "creates", fill='orange', font=text_font)
    
    draw.line([1040, 620, 1040, 750], fill='orange', width=2)  # Student -> Attendance
    draw.text((1050, 680), "marks", fill='orange', font=text_font)
    
    img.save(os.path.join(output_dir, '04_Class_Diagram.jpg'), 'JPEG', quality=95)
    print(" Class Diagram created")

# 4. SEQUENCE DIAGRAM
def create_sequence_diagram():
    width, height = 1400, 1100
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    title_font = get_font(32)
    header_font = get_font(20)
    text_font = get_font(16)
    
    # Title
    draw.text((width//2 - 250, 30), "Sequence Diagram - Mark Attendance", fill='black', font=title_font)
    
    # Actors/Objects
    actors = [
        ("Student", 150),
        ("Mobile App", 400),
        ("Flask Server", 650),
        ("Database", 900),
        ("Email Service", 1150)
    ]
    
    for name, x in actors:
        draw.rectangle([x-60, 100, x+60, 150], outline='blue', fill='lightblue', width=2)
        draw.text((x-50, 115), name, fill='black', font=text_font)
        draw.line([x, 150, x, 1000], fill='blue', width=1)
    
    # Messages
    messages = [
        (150, 400, 200, "1. Scan QR Code"),
        (400, 650, 250, "2. POST /session/token/attend"),
        (650, 900, 300, "3. Validate Location & Network"),
        (900, 650, 350, "4. Student Data"),
        (650, 900, 400, "5. Insert Attendance Record"),
        (900, 650, 450, "6. Success"),
        (650, 1150, 500, "7. Send Email Notification"),
        (1150, 650, 550, "8. Email Sent"),
        (650, 400, 600, "9. Success Response"),
        (400, 150, 650, "10. Show Success Message")
    ]
    
    for x1, x2, y, text in messages:
        draw.line([x1, y, x2, y], fill='green', width=2)
        if x1 < x2:
            draw.polygon([(x2-10, y-5), (x2, y), (x2-10, y+5)], fill='green')
        else:
            draw.polygon([(x2+10, y-5), (x2, y), (x2+10, y+5)], fill='green')
        draw.text((min(x1, x2) + 20, y-20), text, fill='black', font=text_font)
    
    img.save(os.path.join(output_dir, '06_Sequence_Diagram.jpg'), 'JPEG', quality=95)
    print(" Sequence Diagram created")

# 5. ACTIVITY DIAGRAM
def create_activity_diagram():
    width, height = 1000, 1400
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    title_font = get_font(32)
    header_font = get_font(20)
    text_font = get_font(16)
    
    # Title
    draw.text((width//2 - 200, 30), "Activity Diagram - Mark Attendance", fill='black', font=title_font)
    
    # Start node
    draw.ellipse([450, 100, 550, 150], fill='green', outline='darkgreen', width=3)
    draw.text((480, 115), "Start", fill='white', font=header_font)
    
    # Activities
    activities = [
        (200, "Student scans QR code"),
        (270, "Check if logged in"),
        (370, "Verify network match"),
        (470, "Check GPS location"),
        (570, "Validate distance"),
        (670, "Record attendance"),
        (770, "Send email notification"),
        (870, "Show success message")
    ]
    
    for y, text in activities:
        draw.rectangle([300, y, 700, y+60], outline='blue', fill='lightblue', width=2)
        text_width = len(text) * 8
        draw.text((500 - text_width//2, y+20), text, fill='black', font=text_font)
        if y > 200:
            draw.line([500, y-30, 500, y], fill='black', width=2)
            draw.polygon([(495, y-5), (500, y), (505, y-5)], fill='black')
    
    draw.line([500, 150, 500, 200], fill='black', width=2)
    
    # Decision diamonds
    decisions = [
        (340, "Logged in?"),
        (440, "Network OK?"),
        (540, "GPS OK?"),
        (640, "In range?")
    ]
    
    for y, text in decisions:
        draw.polygon([(500, y-30), (580, y), (500, y+30), (420, y)], outline='red', fill='lightyellow', width=2)
        draw.text((460, y-10), text, fill='black', font=text_font)
        
        # No path
        draw.line([580, y, 750, y], fill='red', width=2)
        draw.text((650, y-20), "No", fill='red', font=text_font)
        draw.line([750, y, 750, 1100], fill='red', width=2)
        
        # Yes path (continue down)
        draw.line([500, y+30, 500, y+70], fill='green', width=2)
        draw.text((510, y+40), "Yes", fill='green', font=text_font)
    
    # End node
    draw.ellipse([450, 1100, 550, 1150], fill='red', outline='darkred', width=3)
    draw.text((485, 1115), "End", fill='white', font=header_font)
    
    draw.line([500, 930, 500, 1100], fill='black', width=2)
    draw.line([750, 1125, 550, 1125], fill='red', width=2)
    
    img.save(os.path.join(output_dir, '05_Activity_Diagram.jpg'), 'JPEG', quality=95)
    print(" Activity Diagram created")

# Run all diagram generations
if __name__ == "__main__":
    print("Generating UML Diagrams for Smart Attendance System...")
    print("="*60)
    
    create_use_case_diagram()
    create_er_diagram()
    create_class_diagram()
    create_sequence_diagram()
    create_activity_diagram()
    
    print("="*60)
    print("All diagrams generated successfully!")
    print(f"Location: {output_dir}")
    print("\nGenerated files:")
    print("- 02_ER_Diagram.jpg")
    print("- 03_Use_Case_Diagram.jpg")
    print("- 04_Class_Diagram.jpg")
    print("- 05_Activity_Diagram.jpg")
    print("- 06_Sequence_Diagram.jpg")



