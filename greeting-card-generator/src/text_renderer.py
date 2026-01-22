from PIL import Image, ImageDraw, ImageFont
from typing import Tuple, Dict, List
import textwrap
from .utils import setup_logger

logger = setup_logger(__name__)

class TextRenderer:
    def __init__(self, font_dir: str = "fonts"):
        self.font_dir = font_dir # In a real scenario, we might scan this dir

    def _load_font(self, font_path: str, size: int) -> ImageFont.FreeTypeFont:
        try:
            return ImageFont.truetype(font_path, size)
        except OSError:
            # Fallback to default if font not found
            logger.warning(f"Font not found at {font_path}, using default.")
            return ImageFont.load_default()

    def _get_wrapped_text(self, text: str, font: ImageFont.FreeTypeFont, max_width: int, draw: ImageDraw.ImageDraw) -> List[str]:
        """
        Wraps text to fit within max_width using the given font.
        """
        lines = []
        # Fallback for load_default() which might not have getbbox
        if isinstance(font, ImageFont.ImageFont):
             # Basic approximation for default font
             avg_char_width = 7 # approx
             chars_per_line = max(1, max_width // avg_char_width)
             return textwrap.wrap(text, width=chars_per_line)

        # Binary search or iterative approach for accurate wrapping is expensive but precise.
        # Check average character width for initial estimate
        bbox = draw.textbbox((0, 0), "A", font=font) # left, top, right, bottom
        char_w = bbox[2] - bbox[0]
        if char_w == 0: char_w = 1 # prevent zero div
        
        # approximate characters per line
        width_chars = max(1, int(max_width / char_w * 1.5)) # start slightly optimistic
        
        return textwrap.wrap(text, width=width_chars) 
        # Note: textwrap.wrap uses character count, not pixels. 
        # For variable width fonts, we really should measure.
        # But for MVP, textwrap with an estimated char width is common. 
        # A Better "Production" way is to reduce line width until it fits.
        
    def _fit_text(self, draw: ImageDraw.ImageDraw, text: str, max_width: int, max_height: int, 
                  font_path: str, start_size: int, color: str) -> Tuple[List[str], ImageFont.FreeTypeFont]:
        """
        Adjusts font size and wraps text until it fits within box.
        """
        size = start_size
        min_size = 10
        
        while size >= min_size:
            font = self._load_font(font_path, size)
            
            # 1. Attempt wrapping based on approximate "average" char width first
            # To be more precise: measure logical line fitting.
            words = text.split()
            lines = []
            current_line = []
            
            # Simple word-by-word packer
            valid_size = True
            for word in words:
                test_line = ' '.join(current_line + [word])
                bbox = draw.textbbox((0, 0), test_line, font=font)
                w = bbox[2] - bbox[0]
                if w <= max_width:
                    current_line.append(word)
                else:
                    if current_line:
                        lines.append(' '.join(current_line))
                        current_line = [word]
                        # Check if single word is too long
                        bbox = draw.textbbox((0, 0), word, font=font)
                        if (bbox[2] - bbox[0]) > max_width:
                            valid_size = False # Word too wide even alone
                            break
                    else:
                        # First word is too long
                        valid_size = False
                        break
            if current_line:
                lines.append(' '.join(current_line))
                
            if not valid_size:
                size -= 2
                continue

            # 2. Check total height
            # ascent, descent = font.getmetrics()
            # line_height = ascent + descent
            # total_height = line_height * len(lines)
            
            # More accurate height check
            total_height = 0
            for line in lines:
                bbox = draw.textbbox((0, 0), line, font=font)
                h = bbox[3] - bbox[1]
                total_height += h * 1.2 # 1.2 line height factor
            
            if total_height <= max_height:
                return lines, font
            
            size -= 2
            
        return [text], self._load_font(font_path, min_size)

    def draw_dynamic_text(self, image: Image.Image, text: str, config: Dict) -> Image.Image:
        """
        Draws text onto the image based on config.
        config: {x, y, max_width, max_height, font_path, font_color, default_font_size, align}
        """
        draw = ImageDraw.Draw(image)
        
        lines, font = self._fit_text(
            draw, 
            text, 
            config['max_width'], 
            config['max_height'], 
            config.get('font_path', 'arial.ttf'), # Default fallback
            config['default_font_size'],
            config['font_color']
        )
        
        x, y = config['x'], config['y']
        color = config['font_color']
        align = config.get('align', 'left')
        
        # Calculate line height
        # approximate
        bbox = draw.textbbox((0, 0), "Ag", font=font)
        line_height = (bbox[3] - bbox[1]) * 1.2
        
        current_y = y
        
        for line in lines:
            # Calculate X for alignment
            line_bbox = draw.textbbox((0, 0), line, font=font)
            line_w = line_bbox[2] - line_bbox[0]
            
            draw_x = x
            if align == 'center':
                draw_x = x + (config['max_width'] - line_w) // 2
            elif align == 'right':
                draw_x = x + (config['max_width'] - line_w)
            
            draw.text((draw_x, current_y), line, font=font, fill=color)
            current_y += line_height
            
        return image
