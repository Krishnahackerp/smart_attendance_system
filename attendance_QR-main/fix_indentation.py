#!/usr/bin/env python3
"""Fix indentation in student_attend.html"""

filepath = r'c:\Users\user\Desktop\SmartAttendance\attendance_QR-main\templates\student_attend.html'

# Read the file
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix indentation for lines 45 and 46
# They should have 8 spaces like line 44, not 4 spaces
content = content.replace(
    "    const adminLon = {{ admin_lon",
    "        const adminLon = {{ admin_lon"
)
content = content.replace(
    "    const maxRadius = {{ radius }}",
    "        const maxRadius = {{ radius }}"
)

# Write back
with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed indentation for adminLon and maxRadius lines")
