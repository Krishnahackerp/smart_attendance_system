import os

path = r'templates/admin_dashboard_v2.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Exact string from the file as seen in 'type' output (bad version)
bad_part = 'var currentSessionId = {{ current_session["id"] }\n        };'
good_part = 'var currentSessionId = {{ current_session["id"] }};'

if bad_part in content:
    print("Found bad content. Fixing...")
    content = content.replace(bad_part, good_part)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Fixed.")
else:
    print("Bad content exact match failed. Checking with regex...")
    import re
    # Looser regex to catch variations in whitespace
    pattern = re.compile(r'var currentSessionId\s*=\s*{{\s*current_session\["id"\]\s*}\s*};?')
    
    if pattern.search(content):
        # This regex matches the bad pattern (missing closing brace for jinja)
        # Wait, the error is unexpected '}'. 
        # The line seen in type output is: var currentSessionId = {{ current_session["id"] }
        # And next line: };
        
        # Let's just find the specific line index
        lines = content.splitlines()
        for i, line in enumerate(lines):
            if 'var currentSessionId = {{ current_session["id"] }' in line and '}}' not in line:
                print(f"Found bad line at {i+1}: {line}")
                lines[i] = '            var currentSessionId = {{ current_session["id"] }};'
                with open(path, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(lines))
                print("Fixed via line replacement.")
                break
    else:
        print("Could not find bad pattern.")
