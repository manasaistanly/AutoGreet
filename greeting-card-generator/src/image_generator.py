import json
import os
from pathlib import Path
from PIL import Image
from typing import Dict, List, Any

from .text_renderer import TextRenderer
from .resizer import resize_for_all_formats
from .utils import setup_logger, sanitize_filename

logger = setup_logger(__name__)

class CardGenerator:
    def __init__(self, templates_dir: Path, output_dir: Path, fonts_dir: Path):
        self.templates_dir = templates_dir
        self.output_dir = output_dir
        self.renderer = TextRenderer(font_dir=str(fonts_dir))
        self.fonts_dir = fonts_dir

    def process_batch(self, records: List[Dict]):
        """
        Process a list of greeting records.
        """
        success_count = 0
        failure_count = 0

        for record in records:
            try:
                self._process_single(record)
                success_count += 1
            except Exception as e:
                logger.error(f"Failed to process record for {record.get('recipient_name', 'Unknown')}: {e}")
                failure_count += 1
                
        logger.info(f"Batch processing complete. Success: {success_count}, Failed: {failure_count}")

    def _process_single(self, record: Dict):
        template_id = record['template_id']
        template_path = self.templates_dir / template_id / "template.png"
        config_path = self.templates_dir / template_id / "config.json"

        if not template_path.exists() or not config_path.exists():
            raise FileNotFoundError(f"Template files missing for ID: {template_id}")

        # Load Template
        with Image.open(template_path) as img:
            # Convert to RGBA to ensure alpha channel support
            base_image = img.convert("RGBA")
        
        # Load Config
        with open(config_path, 'r') as f:
            config = json.load(f)

        # Overlay Text
        # We iterate through keys in config that match our record fields
        processed_image = base_image.copy()
        
        text_fields = ['recipient_name', 'occasion', 'message', 'sender_name']
        
        for field in text_fields:
            if field in config and field in record:
                field_config = config[field]
                text_content = record[field]
                
                # Resolve font path
                font_name = field_config.get('font_path', 'arial.ttf')
                # If path is not absolute, check in fonts dir
                if not os.path.isabs(font_name):
                    # Check if it exists in fonts dir
                    potential_path = self.fonts_dir / font_name
                    if potential_path.exists():
                        field_config['font_path'] = str(potential_path)
                    else:
                        # Keep as is, might be system font
                        pass
                
                processed_image = self.renderer.draw_dynamic_text(
                    processed_image, 
                    str(text_content), 
                    field_config
                )

        # Generate Sizes
        resized_images = resize_for_all_formats(processed_image)

        # Save Outputs
        # Filename format: {template_id}_{recipient_name}_{size}.png
        sanitized_recipient = sanitize_filename(record['recipient_name'])
        sanitized_template = sanitize_filename(template_id)
        
        for size_name, image in resized_images.items():
            filename = f"{sanitized_template}_{sanitized_recipient}_{size_name}.png"
            out_path = self.output_dir / size_name / filename
            
            # Convert back to RGB if saving as JPEG, but Requirement says PNG input/output usually.
            # PNG supports RGBA.
            image.save(out_path, "PNG")
            
        logger.debug(f"Generated images for {record['recipient_name']}")
