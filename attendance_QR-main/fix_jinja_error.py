import re

# Read the file
with open(r'c:\Users\user\Desktop\SmartAttendance\attendance_QR-main\templates\teacher_dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the Jinja2 syntax error on line 147
# Replace: var currentSessionId = {{ current_session["id"] }
# With: var currentSessionId = {{ current_session["id"] }};
content = content.replace(
    'var currentSessionId = {{ current_session["id"] }',
    'var currentSessionId = {{ current_session["id"] }};'
)

# Also fix the structure issue - remove the orphaned };
content = re.sub(
    r'var currentSessionId = {{ current_session\["id"\] }};[\r\n]+\s+};',
    'var currentSessionId = {{ current_session["id"] }};',
    content
)

# Write back
with open(r'c:\Users\user\Desktop\SmartAttendance\attendance_QR-main\templates\teacher_dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed Jinja2 syntax error in teacher_dashboard.html")
