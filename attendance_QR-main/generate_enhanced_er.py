"""
Generate Enhanced ER Diagram for Smart Attendance System
- Professional crow's foot notation
- Color-coded entities
- Clear PK/FK indicators
- Detailed cardinality
"""

from PIL import Image, ImageDraw, ImageFont

def get_font(size):
    try:
        return ImageFont.truetype("arial.ttf", size)
    except:
        return ImageFont.load_default()

def create_enhanced_er_diagram():
    width, height = 1800, 1200
    img = Image.new('RGB', (width, height), '#F5F5F5')
    draw = ImageDraw.Draw(img)
    
    title_font = get_font(36)
    header_font = get_font(22)
    text_font = get_font(17)
    small_font = get_font(14)
    
    # Title
    draw.text((width//2 - 280, 30), "Entity Relationship Diagram", fill='#1a1a1a', font=title_font)
    draw.text((width//2 - 250, 75), "Smart Attendance System (Enhanced)", fill='#666', font=header_font)
    
    # Legend
    legend_x, legend_y = 50, 120
    draw.rectangle([legend_x, legend_y, legend_x+250, legend_y+120], outline='#333', fill='white', width=2)
    draw.text((legend_x+10, legend_y+5), "LEGEND", fill='#333', font=header_font)
    draw.rectangle([legend_x+10, legend_y+35, legend_x+30, legend_y+50], fill='#FFE5E5', outline='#CC0000', width=1)
    draw.text((legend_x+40, legend_y+35), "User Entities", fill='#333', font=text_font)
    draw.rectangle([legend_x+10, legend_y+60, legend_x+30, legend_y+75], fill='#E5F5FF', outline='#0066CC', width=1)
    draw.text((legend_x+40, legend_y+60), "Core Entities", fill='#333', font=text_font)
    draw.rectangle([legend_x+10, legend_y+85, legend_x+30, legend_y+100], fill='#F0FFE5', outline='#00AA00', width=1)
    draw.text((legend_x+40, legend_y+85), "Transaction Entities", fill='#333', font=text_font)
    
    # Entities with enhanced styling
    def draw_entity(name, x, y, attrs, color_bg, color_border):
        box_height = 70 + len(attrs) * 26
        # Shadow
        draw.rectangle([x+5, y+5, x+285, y+box_height+5], fill='#CCCCCC')
        # Main box
        draw.rectangle([x, y, x+280, y+box_height], outline=color_border, fill=color_bg, width=3)
        # Header
        draw.rectangle([x, y, x+280, y+45], fill=color_border)
        draw.text((x+15, y+10), name, fill='white', font=header_font)
        
        # Attributes
        for i, (attr, is_pk, is_fk) in enumerate(attrs):
            y_pos = y + 55 + i * 26
            if is_pk:
                draw.text((x+10, y_pos), "🔑", fill='#FFD700', font=text_font)
                draw.text((x+35, y_pos), attr, fill='#000', font=text_font)
            elif is_fk:
                draw.text((x+10, y_pos), "🔗", fill='#4169E1', font=text_font)
                draw.text((x+35, y_pos), attr, fill='#4169E1', font=text_font)
            else:
                draw.text((x+35, y_pos), attr, fill='#333', font=text_font)
    
    # USER ENTITIES (Red theme)
    draw_entity("ADMINS", 100, 300, [
        ("id", True, False),
        ("username", False, False),
        ("password", False, False)
    ], '#FFE5E5', '#CC0000')
    
    draw_entity("TEACHERS", 100, 500, [
        ("id", True, False),
        ("name", False, False),
        ("email (UNIQUE)", False, False),
        ("password", False, False)
    ], '#FFE5E5', '#CC0000')
    
    draw_entity("STUDENT_USERS", 100, 750, [
        ("id", True, False),
        ("roll_no (UNIQUE)", False, False),
        ("name", False, False),
        ("email (UNIQUE)", False, False),
        ("password", False, False)
    ], '#FFE5E5', '#CC0000')
    
    # CORE ENTITIES (Blue theme)
    draw_entity("STUDENTS", 550, 450, [
        ("id", True, False),
        ("roll_no", False, False),
        ("name", False, False)
    ], '#E5F5FF', '#0066CC')
    
    draw_entity("SESSIONS", 1050, 300, [
        ("id", True, False),
        ("class_name", False, False),
        ("session_date", False, False),
        ("token (UNIQUE)", False, False),
        ("is_open", False, False),
        ("course", False, False),
        ("year", False, False),
        ("division", False, False),
        ("subject", False, False),
        ("latitude", False, False),
        ("longitude", False, False),
        ("radius", False, False),
        ("allowed_ip", False, False),
        ("allowed_network", False, False)
    ], '#E5F5FF', '#0066CC')
    
    # TRANSACTION ENTITY (Green theme)
    draw_entity("ATTENDANCE", 1050, 750, [
        ("id", True, False),
        ("session_id", False, True),
        ("student_id", False, True),
        ("timestamp", False, False),
        ("UNIQUE(session, student)", False, False)
    ], '#F0FFE5', '#00AA00')
    
    # Relationships with Crow's Foot Notation
    def draw_relationship(x1, y1, x2, y2, label, cardinality_start, cardinality_end):
        # Main line
        draw.line([x1, y1, x2, y2], fill='#FF6600', width=4)
        
        # Cardinality markers
        if cardinality_start == "1":
            draw.line([x1-10, y1-10, x1, y1], fill='#FF6600', width=3)
            draw.line([x1-10, y1+10, x1, y1], fill='#FF6600', width=3)
        elif cardinality_start == "N":
            # Crow's foot
            draw.line([x1-15, y1-12, x1, y1], fill='#FF6600', width=3)
            draw.line([x1-15, y1, x1, y1], fill='#FF6600', width=3)
            draw.line([x1-15, y1+12, x1, y1], fill='#FF6600', width=3)
        
        if cardinality_end == "1":
            draw.line([x2+10, y2-10, x2, y2], fill='#FF6600', width=3)
            draw.line([x2+10, y2+10, x2, y2], fill='#FF6600', width=3)
        elif cardinality_end == "N":
            # Crow's foot
            draw.line([x2+15, y2-12, x2, y2], fill='#FF6600', width=3)
            draw.line([x2+15, y2, x2, y2], fill='#FF6600', width=3)
            draw.line([x2+15, y2+12, x2, y2], fill='#FF6600', width=3)
        
        # Label
        mid_x, mid_y = (x1 + x2) // 2, (y1 + y2) // 2
        draw.rectangle([mid_x-40, mid_y-15, mid_x+40, mid_y+15], fill='white', outline='#FF6600', width=2)
        draw.text((mid_x-30, mid_y-8), label, fill='#FF6600', font=text_font)
    
    # TEACHERS creates SESSIONS (1:N)
    draw_relationship(380, 580, 1050, 450, "creates", "1", "N")
    
    # STUDENTS marks ATTENDANCE (1:N)
    draw_relationship(830, 530, 1050, 850, "marks", "1", "N")
    
    # SESSIONS has ATTENDANCE (1:N)
    draw_relationship(1190, 675, 1190, 750, "has", "1", "N")
    
    # Additional relationship line (Students sync with Student_Users)
    draw.line([380, 850, 550, 530], fill='#999', width=2, )
    draw.text((440, 670), "syncs", fill='#666', font=small_font)
    
    # Notes
    note_y = 1050
    draw.rectangle([100, note_y, 800, note_y+120], fill='#FFFACD', outline='#FFD700', width=2)
    draw.text((110, note_y+10), "NOTES:", fill='#333', font=header_font)
    draw.text((110, note_y+40), "- PK = Primary Key (🔑), FK = Foreign Key (🔗)", fill='#333', font=text_font)
    draw.text((110, note_y+65), "- UNIQUE constraints ensure data integrity", fill='#333', font=text_font)
    draw.text((110, note_y+90), "- Crow's Foot: (1) = One, (N) = Many", fill='#333', font=text_font)
    
    img.save(r'C:\Users\user\Desktop\SmartAttendance\attendance_QR-main\02_ER_Diagram.jpg', 'JPEG', quality=95)
    print("Enhanced ER Diagram created successfully!")
    print("Location: C:\\Users\\user\\Desktop\\SmartAttendance\\attendance_QR-main\\02_ER_Diagram.jpg")

if __name__ == "__main__":
    create_enhanced_er_diagram()
