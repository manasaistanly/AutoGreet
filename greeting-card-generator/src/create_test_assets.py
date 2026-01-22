import os
import json
from pathlib import Path
from PIL import Image, ImageDraw

def create_dummy_assets():
    root = Path(__file__).parent.parent
    
    # 1. Create Template (Birthday)
    template_dir = root / "templates" / "birthday"
    template_dir.mkdir(parents=True, exist_ok=True)
    
    # 1. Create Template (Birthday) - Festive Green Script
    template_dir = root / "templates" / "birthday"
    template_dir.mkdir(parents=True, exist_ok=True)
    
    # Reference Color: Light Green #d4f5d1 (approx)
    width, height = 1080, 1080
    bg_color = '#e3fcdb' # Light lime green
    img = Image.new('RGB', (width, height), color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Draw Bunting / Flags at top
    # Simple triangle line
    flag_y = 100
    flag_size = 60
    import math
    for i in range(0, width, 100):
        # Alternate colors for flags
        color = '#f59e0b' if (i // 100) % 2 == 0 else '#3b82f6' # Amber / Blue
        if (i // 100) % 3 == 0: color = '#ef4444' # Red
        
        # Triangle points
        p1 = (i + 10, flag_y)
        p2 = (i + 90, flag_y)
        p3 = (i + 50, flag_y + flag_size * 1.5)
        draw.polygon([p1, p2, p3], fill=color)
        
    # Confetti / Party elements (Circles)
    import random
    random.seed(42) # Deterministic confetti
    colors = ['#f472b6', '#34d399', '#60a5fa', '#fbbf24']
    for _ in range(30):
        cx = random.randint(0, width)
        # Avoid center text area
        cy = random.randint(0, height)
        if 300 < cy < 900: continue 
        
        r = random.randint(10, 25)
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=random.choice(colors))

    img.save(template_dir / "template.png")
    
    # 2. Update Config for Stylish Fonts
    config = {
        "occasion": {
            "x": 0, "y": 380, "max_width": 1080, "max_height": 150, 
            "font_color": "#166534", "default_font_size": 100, "align": "center", # Green-800
            "font_path": "Pacifico-Regular.ttf"
        },
        "recipient_name": {
            "x": 0, "y": 520, "max_width": 1080, "max_height": 180, 
            "font_color": "#15803d", "default_font_size": 120, "align": "center", # Green-700
            "font_path": "Pacifico-Regular.ttf"
        },
        "message": {
            "x": 150, "y": 720, "max_width": 780, "max_height": 300, 
            "font_color": "#374151", "default_font_size": 55, "align": "center", # Gray-700
            "font_path": "DancingScript-Regular.ttf"
        },
        "sender_name": {
            "x": 0, "y": 980, "max_width": 1080, "max_height": 80, 
            "font_color": "#4b5563", "default_font_size": 40, "align": "center", # Gray-600
            "font_path": "DancingScript-Regular.ttf"
        }
    }
    
    with open(template_dir / "config.json", 'w') as f:
        json.dump(config, f, indent=4)
        
    # 3. Create CSV
    csv_content = """template_id,recipient_name,occasion,message,sender_name
birthday,Rahul,Happy Birthday,"Wishing you a fantastic day filled with joy and laughter! Have a great year ahead.",Team Acme
birthday,Sara,Happy Birthday,"Have a wonderful birthday!",John Doe
"""
    with open(root / "input" / "greetings.csv", 'w') as f:
        f.write(csv_content)

    print("Dummy assets created.")

if __name__ == "__main__":
    create_dummy_assets()
