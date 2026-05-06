"""
Enhanced ER Diagram with Improved Relationship Visualization
- Better spatial layout
- Clear relationship diamond connectors
- Detailed cardinality notation
- Grouped attributes by type
"""

from PIL import Image, ImageDraw, ImageFont

def get_font(size):
    try:
        return ImageFont.truetype("arial.ttf", size)
    except:
        return ImageFont.load_default()

def create_improved_er_diagram():
    width, height = 2000, 1400
    img = Image.new('RGB', (width, height), '#FAFAFA')
    draw = ImageDraw.Draw(img)
    
    title_font = get_font(38)
    header_font = get_font(24)
    text_font = get_font(18)
    small_font = get_font(15)
    
    # Title with background
    draw.rectangle([0, 0, width, 110], fill='#2C3E50')
    draw.text((width//2 - 320, 25), "ENTITY RELATIONSHIP DIAGRAM", fill='white', font=title_font)
    draw.text((width//2 - 280, 70), "Smart QR-Based Attendance System", fill='#BDC3C7', font=header_font)
    
    # Enhanced entity drawing function
    def draw_entity(name, x, y, pk_attrs, regular_attrs, unique_attrs, entity_type="normal"):
        all_attrs = pk_attrs + regular_attrs + unique_attrs
        box_height = 90 + len(all_attrs) * 28
        
        # Color scheme
        if entity_type == "user":
            header_color = '#E74C3C'
            body_color = '#FADBD8'
        elif entity_type == "core":
            header_color = '#3498DB'
            body_color = '#D6EAF8'
        else:  # transaction
            header_color = '#27AE60'
            body_color = '#D5F4E6'
        
        # Shadow
        draw.rectangle([x+6, y+6, x+326, y+box_height+6], fill='#BDC3C7')
        
        # Main box with rounded corners effect
        draw.rectangle([x, y, x+320, y+box_height], fill=body_color, outline=header_color, width=4)
        
        # Header section
        draw.rectangle([x, y, x+320, y+50], fill=header_color)
        draw.text((x+20, y+12), name, fill='white', font=header_font)
        
        # Separator line
        draw.line([x, y+50, x+320, y+50], fill=header_color, width=3)
        
        y_pos = y + 60
        
        # Draw PK attributes
        for attr in pk_attrs:
            draw.ellipse([x+15, y_pos+5, x+25, y_pos+15], fill='#F39C12', outline='#D68910', width=2)
            draw.text((x+35, y_pos), f"{attr} (PK)", fill='#000', font=text_font)
            y_pos += 28
        
        # Draw regular attributes
        for attr in regular_attrs:
            draw.ellipse([x+15, y_pos+5, x+25, y_pos+15], fill='#ECF0F1', outline='#95A5A6', width=2)
            draw.text((x+35, y_pos), attr, fill='#2C3E50', font=text_font)
            y_pos += 28
        
        # Draw unique attributes
        for attr in unique_attrs:
            draw.ellipse([x+15, y_pos+5, x+25, y_pos+15], fill='#9B59B6', outline='#7D3C98', width=2)
            draw.text((x+35, y_pos), f"{attr} (UNIQUE)", fill='#2C3E50', font=text_font)
            y_pos += 28
        
        return (x + 160, y + box_height//2)  # Return center point
    
    # Draw relationship diamond
    def draw_relationship(x, y, name, cardinality):
        size = 80
        # Diamond shape
        points = [(x, y-size//2), (x+size//2, y), (x, y+size//2), (x-size//2, y)]
        draw.polygon(points, fill='#F39C12', outline='#D68910', width=3)
        
        # Relationship name
        name_width = len(name) * 10
        draw.text((x - name_width//2, y-10), name, fill='white', font=header_font)
        
        # Cardinality
        draw.text((x - 15, y+size//2 + 10), cardinality, fill='#E67E22', font=text_font)
    
    # Position entities in a logical layout
    # USER ENTITIES (Left side)
    admin_center = draw_entity("ADMINS", 100, 200, 
                               ["id"], 
                               ["username", "password"], 
                               [], "user")
    
    teacher_center = draw_entity("TEACHERS", 100, 450, 
                                 ["id"], 
                                 ["name", "email", "password"], 
                                 ["email"], "user")
    
    student_user_center = draw_entity("STUDENT_USERS", 100, 760, 
                                      ["id"], 
                                      ["name", "password"], 
                                      ["roll_no", "email"], "user")
    
    # CORE ENTITIES (Middle)
    student_center = draw_entity("STUDENTS", 600, 540, 
                                 ["id"], 
                                 ["roll_no", "name"], 
                                 [], "core")
    
    session_center = draw_entity("SESSIONS", 1200, 200, 
                                 ["id"], 
                                 ["class_name", "session_date", 
                                  "is_open", "course", "year",
                                  "division", "subject",
                                  "latitude", "longitude", "radius",
                                  "allowed_ip", "allowed_network"], 
                                 ["token"], "core")
    
    # TRANSACTION ENTITY (Right bottom)
    attendance_center = draw_entity("ATTENDANCE", 1200, 800, 
                                    ["id"], 
                                    ["timestamp"], 
                                    [], "transaction")
    
    # Add FK indicators with different color
    draw.ellipse([1215, 938, 1225, 948], fill='#3498DB', outline='#2874A6', width=2)
    draw.text((1235, 935), "session_id (FK)", fill='#2874A6', font=text_font)
    draw.ellipse([1215, 966, 1225, 976], fill='#3498DB', outline='#2874A6', width=2)
    draw.text((1235, 963), "student_id (FK)", fill='#2874A6', font=text_font)
    
    # Draw Relationships with detailed connectors
    
    # 1. TEACHERS creates SESSIONS (1:N)
    rel1_x, rel1_y = 850, 370
    draw_relationship(rel1_x, rel1_y, "creates", "1:N")
    draw.line([teacher_center[0]+160, teacher_center[1], rel1_x-40, rel1_y], fill='#E67E22', width=4)
    draw.line([rel1_x+40, rel1_y, session_center[0]-160, session_center[1]], fill='#E67E22', width=4)
    
    # Cardinality labels
    draw.text((teacher_center[0]+170, teacher_center[1]-20), "1", fill='#E67E22', font=header_font)
    draw.text((session_center[0]-190, session_center[1]-20), "N", fill='#E67E22', font=header_font)
    
    # 2. STUDENTS marks ATTENDANCE (1:N)
    rel2_x, rel2_y = 900, 920
    draw_relationship(rel2_x, rel2_y, "marks", "1:N")
    draw.line([student_center[0]+160, student_center[1]+80, rel2_x-40, rel2_y], fill='#E67E22', width=4)
    draw.line([rel2_x+40, rel2_y, attendance_center[0]-160, attendance_center[1]+40], fill='#E67E22', width=4)
    
    # Cardinality labels
    draw.text((student_center[0]+170, student_center[1]+70), "1", fill='#E67E22', font=header_font)
    draw.text((attendance_center[0]-190, attendance_center[1]+30), "N", fill='#E67E22', font=header_font)
    
    # 3. SESSIONS has ATTENDANCE (1:N)
    rel3_x, rel3_y = 1360, 650
    draw_relationship(rel3_x, rel3_y, "has", "1:N")
    draw.line([session_center[0], session_center[1]+200, rel3_x, rel3_y-40], fill='#E67E22', width=4)
    draw.line([rel3_x, rel3_y+40, attendance_center[0], attendance_center[1]-80], fill='#E67E22', width=4)
    
    # Cardinality labels
    draw.text((session_center[0]+20, session_center[1]+190), "1", fill='#E67E22', font=header_font)
    draw.text((attendance_center[0]+20, attendance_center[1]-110), "N", fill='#E67E22', font=header_font)
    
    # 4. Sync relationship (dotted line for optional relationship)
    for i in range(0, 300, 20):
        draw.line([student_user_center[0]+160, student_user_center[1]-i, 
                   student_center[0]-160, student_center[1]+50], fill='#95A5A6', width=2)
    draw.text((420, 700), "syncs", fill='#7F8C8D', font=text_font)
    draw.text((420, 720), "(1:1)", fill='#7F8C8D', font=small_font)
    
    # Legend Box
    legend_x, legend_y = 1550, 200
    draw.rectangle([legend_x, legend_y, legend_x+380, legend_y+260], fill='white', outline='#34495E', width=3)
    draw.rectangle([legend_x, legend_y, legend_x+380, legend_y+45], fill='#34495E')
    draw.text((legend_x+120, legend_y+10), "LEGEND", fill='white', font=header_font)
    
    # Legend items
    y_off = legend_y + 60
    draw.ellipse([legend_x+20, y_off, legend_x+35, y_off+15], fill='#F39C12', outline='#D68910', width=2)
    draw.text((legend_x+45, y_off-2), "Primary Key (PK)", fill='#2C3E50', font=text_font)
    
    y_off += 35
    draw.ellipse([legend_x+20, y_off, legend_x+35, y_off+15], fill='#9B59B6', outline='#7D3C98', width=2)
    draw.text((legend_x+45, y_off-2), "Unique Constraint", fill='#2C3E50', font=text_font)
    
    y_off += 35
    draw.ellipse([legend_x+20, y_off, legend_x+35, y_off+15], fill='#3498DB', outline='#2874A6', width=2)
    draw.text((legend_x+45, y_off-2), "Foreign Key (FK)", fill='#2C3E50', font=text_font)
    
    y_off += 35
    points = [(legend_x+27, y_off-10), (legend_x+45, y_off+5), (legend_x+27, y_off+20), (legend_x+10, y_off+5)]
    draw.polygon(points, fill='#F39C12', outline='#D68910', width=2)
    draw.text((legend_x+55, y_off), "Relationship", fill='#2C3E50', font=text_font)
    
    y_off += 40
    draw.text((legend_x+20, y_off), "Cardinality:", fill='#2C3E50', font=header_font)
    y_off += 30
    draw.text((legend_x+30, y_off), "1 = One (Mandatory)", fill='#2C3E50', font=small_font)
    y_off += 25
    draw.text((legend_x+30, y_off), "N = Many", fill='#2C3E50', font=small_font)
    
    # Footer note
    draw.rectangle([100, 1250, 1100, 1350], fill='#ECF0F1', outline='#34495E', width=2)
    draw.text((120, 1260), "DATABASE CONSTRAINTS:", fill='#2C3E50', font=header_font)
    draw.text((120, 1295), "• UNIQUE(session_id, student_id) in ATTENDANCE prevents duplicate attendance", fill='#34495E', font=text_font)
    draw.text((120, 1320), "• Foreign Keys ensure referential integrity between related tables", fill='#34495E', font=text_font)
    
    img.save(r'C:\Users\user\Desktop\SmartAttendance\attendance_QR-main\02_ER_Diagram.jpg', 'JPEG', quality=95)
    print("Improved ER Diagram with enhanced relationships created!")
    print("Location: 02_ER_Diagram.jpg")

if __name__ == "__main__":
    create_improved_er_diagram()
