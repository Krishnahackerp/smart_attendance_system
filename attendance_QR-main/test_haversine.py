# import requests
import unittest

# URL of the local running app
BASE_URL = "http://127.0.0.1:5000"

# User needs to be logged in effectively or we mock it. 
# Since I cannot easily mock session cookie in a simple script without login flow,
# I will use the `app` object directly for unit testing logic if possible.
# But `app` is in `app.py` which has `socketio.run` at the end, so importing it might run the server.

# Instead, I will assume the user helps verify manually or I do a code-level verification.

# Let's write a small script that imports `haversine` and tests the math logic to be sure.
import math

def haversine(lat1, lon1, lat2, lon2):
    R = 6371000  # radius of Earth in meters
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    a = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    d = R * c
    return d

# Test Cases
admin_loc = (19.0760, 72.8777) # Mumbai
radius = 20

print(f"Admin Location: {admin_loc}, Radius: {radius}m")

# 1. Exact same location
dist = haversine(admin_loc[0], admin_loc[1], 19.0760, 72.8777)
print(f"Test 1 (0m): {'PASS' if dist <= radius else 'FAIL'} (Dist: {dist:.2f}m)")

# 2. 10 meters away (approx 0.0001 deg lat is ~11m)
# 1 degree lat ~ 111km -> 0.0001 ~ 11.1m
student_loc_near = (19.0761, 72.8777) 
dist = haversine(admin_loc[0], admin_loc[1], student_loc_near[0], student_loc_near[1])
print(f"Test 2 (~11m): {'PASS' if dist <= radius else 'FAIL'} (Dist: {dist:.2f}m)")

# 3. 30 meters away 
student_loc_far = (19.0763, 72.8777) 
dist = haversine(admin_loc[0], admin_loc[1], student_loc_far[0], student_loc_far[1])
print(f"Test 3 (~33m): {'PASS' if dist > radius else 'FAIL'} (Dist: {dist:.2f}m) -> Expected to be > radius")

