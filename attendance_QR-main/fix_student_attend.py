#!/usr/bin/env python3
"""Fix Jinja2 syntax errors in student_attend.html"""

filepath = r'c:\Users\user\Desktop\SmartAttendance\attendance_QR-main\templates\student_attend.html'

# Read the file
with open(filepath, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Fix line 44 (index 43) - add missing }}
# Fix line 45 (index 44) - remove orphaned };
fixed_lines = []
for i, line in enumerate(lines):
    line_num = i + 1
    
    # Line 44: Fix const adminLat
    if line_num == 44 and "const adminLat" in line and not line.strip().endswith("};"):
        # Add missing }}
        line = line.replace(
            "{{ admin_lat if admin_lat else 'null' }",
            "{{ admin_lat if admin_lat else 'null' }};"
        )
        fixed_lines.append(line)
        print(f"Fixed line {line_num}: {line.strip()}")
    
    # Line 45: Check if it's just }; and skip it
    elif line_num == 45 and line.strip() == "};":
        print(f"Skipped orphaned line {line_num}: {line.strip()}")
        continue  # Skip this line
    
    else:
        fixed_lines.append(line)

# Write back
with open(filepath, 'w', encoding='utf-8') as f:
    f.writelines(fixed_lines)

print("\nDone! Fixed student_attend.html")
print("Lines 44-47 should now be:")
print("  const adminLat = {{ admin_lat if admin_lat else 'null' }};")
print("  const adminLon = {{ admin_lon if admin_lon else 'null' }};")
print("  const maxRadius = {{ radius }};")
