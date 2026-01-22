from PIL import Image, ImageFilter
from .utils import setup_logger

logger = setup_logger(__name__)

TARGET_SIZES = {
    'square': (1080, 1080),
    'portrait': (1080, 1350),
    'landscape': (1200, 628)
}

def resize_for_all_formats(original_image: Image.Image) -> dict[str, Image.Image]:
    """
    Generates all required sizes from the original image.
    Uses a 'fit and pad' strategy with a blurred background.
    """
    outputs = {}
    
    for name, target_size in TARGET_SIZES.items():
        outputs[name] = _create_resized_image(original_image, target_size)
    
    return outputs

def _create_resized_image(image: Image.Image, target_size: tuple[int, int]) -> Image.Image:
    target_w, target_h = target_size
    img_w, img_h = image.size
    
    # 1. Create background (blurred version of original)
    # Fill target size
    # logical strategy: scale original to cover target, then blur
    ratio = max(target_w / img_w, target_h / img_h)
    bg_w, bg_h = int(img_w * ratio), int(img_h * ratio)
    background = image.resize((bg_w, bg_h), Image.Resampling.LANCZOS)
    
    # Center crop background to target size
    left = (bg_w - target_w) // 2
    top = (bg_h - target_h) // 2
    background = background.crop((left, top, left + target_w, top + target_h))
    
    # Blur
    background = background.filter(ImageFilter.GaussianBlur(radius=20))
    
    # 2. Fit original image (centered)
    # Scale down if it doesn't fit, or keep original if it fits?
    # Usually we want it "contain" style
    ratio_fit = min(target_w / img_w, target_h / img_h)
    
    # If image is smaller than target, maybe don't upscale? 
    # But usually for consistency we scale to fit at least one dimension
    # Let's upscale if small, downscale if big.
    new_w = int(img_w * ratio_fit)
    new_h = int(img_h * ratio_fit)
    
    # Safety check for size 0
    if new_w <= 0: new_w = 1
    if new_h <= 0: new_h = 1

    foreground = image.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # 3. Composite
    pos_x = (target_w - new_w) // 2
    pos_y = (target_h - new_h) // 2
    
    final_image = background.copy()
    final_image.paste(foreground, (pos_x, pos_y))
    
    return final_image
