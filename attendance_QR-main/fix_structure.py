import re

# Read the file
with open(r'c:\Users\user\Desktop\SmartAttendance\attendance_QR-main\templates\teacher_dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the literal backtick issue
content = content.replace('`r`n`r`n', '\r\n\r\n')

# Now fix the structure - move the orphaned }; and the if statement properly
# Pattern: find the socket.on section and fix it
pattern = r"(socket\.on\('new_attendance', function \(data\) \{[\r\n]+\s+// Check if this update is for the current session[\r\n]+\s+var currentSessionId = \{\{ current_session\[\"id\"\] \}\};)[\r\n]+\s+\};[\r\n]+[\r\n]+\s+(if \(data\.session_id)"
replacement = r"\1\r\n\r\n            \2"

content = re.sub(pattern, replacement, content)

# Write back
with open(r'c:\Users\user\Desktop\SmartAttendance\attendance_QR-main\templates\teacher_dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed teacher_dashboard.html structure")
