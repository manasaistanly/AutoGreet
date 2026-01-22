import os
import json
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

def create_modern_templates():
    root = Path(__file__).parent.parent
    
    # helper for gradients
    def draw_gradient_rect(draw, w, h, c1, c2):
        for y in range(h):
            r = int(c1[0] + (c2[0] - c1[0]) * y / h)
            g = int(c1[1] + (c2[1] - c1[1]) * y / h)
            b = int(c1[2] + (c2[2] - c1[2]) * y / h)
            draw.line([(0, y), (w, y)], fill=(r, g, b))

    # ==========================================
    # 1. MOOD: Modern Dark Birthday (Midnight Blue & Gold)
    # ==========================================
    name = "modern_birthday"
    t_dir = root / "templates" / name
    t_dir.mkdir(parents=True, exist_ok=True)
    
    # Background: Midnight Blue Gradient
    img = Image.new('RGB', (1080, 1080))
    d = ImageDraw.Draw(img)
    # Gradient from #0f172a (15, 23, 42) to #1e1b4b (30, 27, 75)
    draw_gradient_rect(d, 1080, 1080, (15, 23, 42), (30, 27, 75))
    
    # Gold Accents (Abstract Lines)
    for i in range(5):
        y = 200 + i * 150
        d.line([(0, y), (1080, y-100)], fill='#fbbf24', width=2) # Gold
        
    # Glowing Orbs
    # We fake a glow by drawing concentric circles with decreasing opacity
    # Pillow doesn't do alpha on draw easily without RGBA, so we just use solid colors for MVP or paste
    # Let's use simple circles for "Bokeh"
    for _ in range(20):
        x = random.randint(0, 1080)
        y = random.randint(0, 1080)
        r = random.randint(5, 30)
        d.ellipse([x-r, y-r, x+r, y+r], fill='#fbbf24', outline=None)

    img.save(t_dir / "template.png")
    
    config = {
        "occasion": {
            "x": 0, "y": 200, "max_width": 1080, "max_height": 150, 
            "font_color": "#fbbf24", "default_font_size": 80, "align": "center", # Amber-400
            "font_path": "Pacifico-Regular.ttf"
        },
        "recipient_name": {
            "x": 0, "y": 450, "max_width": 1080, "max_height": 200, 
            "font_color": "#ffffff", "default_font_size": 120, "align": "center",
            "font_path": "arial.ttf"
        },
        "message": {
            "x": 100, "y": 700, "max_width": 880, "max_height": 300, 
            "font_color": "#e2e8f0", "default_font_size": 50, "align": "center", # Slate-200
            "font_path": "arial.ttf"
        },
        "sender_name": {
            "x": 0, "y": 950, "max_width": 1080, "max_height": 80, 
            "font_color": "#94a3b8", "default_font_size": 40, "align": "center",
            "font_path": "arial.ttf"
        }
    }
    with open(t_dir / "config.json", 'w') as f:
        json.dump(config, f, indent=4)


    # ==========================================
    # 2. MOOD: Minimalist Thank You (Warm Beige)
    # ==========================================
    name = "thankyou"
    t_dir = root / "templates" / name
    t_dir.mkdir(parents=True, exist_ok=True)
    
    img = Image.new('RGB', (1080, 1080), color='#fafaf9') # Stone-50
    d = ImageDraw.Draw(img)
    
    # Elegant Border
    d.rectangle([50, 50, 1030, 1030], outline='#78716c', width=4) # Stone-500
    
    # Organic Shape (Leaf/Circle hint)
    d.ellipse([440, 80, 640, 280], fill='#e7e5e4') # Stone-200
    
    img.save(t_dir / "template.png")
    
    config = {
        "occasion": {
            "x": 0, "y": 350, "max_width": 1080, "max_height": 100, 
            "font_color": "#44403c", "default_font_size": 60, "align": "center", # Stone-700
            "font_path": "arial.ttf" # Or serif if available
        },
        "recipient_name": {
            "x": 0, "y": 480, "max_width": 1080, "max_height": 120, 
            "font_color": "#1c1917", "default_font_size": 90, "align": "center", # Stone-900
            "font_path": "Pacifico-Regular.ttf"
        },
        "message": {
            "x": 150, "y": 650, "max_width": 780, "max_height": 300, 
            "font_color": "#57534e", "default_font_size": 45, "align": "center", # Stone-600
            "font_path": "DancingScript-Regular.ttf"
        },
        "sender_name": {
            "x": 0, "y": 950, "max_width": 1080, "max_height": 80, 
            "font_color": "#a8a29e", "default_font_size": 35, "align": "center", # Stone-400
            "font_path": "arial.ttf"
        }
    }
    with open(t_dir / "config.json", 'w') as f:
        json.dump(config, f, indent=4)

    print("Created 'modern_birthday' and 'thankyou' templates.")

if __name__ == "__main__":
    create_modern_templates()
