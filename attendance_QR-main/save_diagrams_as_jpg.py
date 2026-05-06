
from PIL import Image
import os
import glob

# Source directory (Brain Artifacts)
source_dir = r"C:\Users\user\.gemini\antigravity\brain\09877a54-e720-41ec-8876-6bb375b8c26a"
# Destination directory (Project Root)
dest_dir = r"c:\Users\user\Desktop\SmartAttendance\attendance_QR-main"

# Map of partial filename to desired output name
files_to_convert = {
    "system_architecture_diagram": "01_System_Architecture.jpg",
    "entity_relationship_diagram": "02_ER_Diagram.jpg",
    "use_case_diagram": "03_Use_Case_Diagram.jpg",
    "class_diagram": "04_Class_Diagram.jpg",
    "activity_diagram": "05_Activity_Diagram.jpg",
    "sequence_diagram": "06_Sequence_Diagram.jpg"
}

print(f"Converting images from {source_dir} to {dest_dir}...")

for filename in os.listdir(source_dir):
    if filename.endswith(".png"):
        for key, out_name in files_to_convert.items():
            if key in filename:
                src_path = os.path.join(source_dir, filename)
                dest_path = os.path.join(dest_dir, out_name)
                
                try:
                    img = Image.open(src_path)
                    rgb_img = img.convert('RGB')
                    rgb_img.save(dest_path, "JPEG", quality=90)
                    print(f"Success: {out_name}")
                except Exception as e:
                    print(f"Error converting {filename}: {e}")

print("All diagrams converted and saved in project folder.")
