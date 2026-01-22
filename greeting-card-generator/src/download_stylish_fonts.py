import urllib.request
import ssl
import shutil
import os
from pathlib import Path

def download_file(url, filename):
    output_path = Path("greeting-card-generator/fonts") / filename
    output_path.parent.mkdir(exist_ok=True)
    
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    print(f"Downloading {filename}...")
    try:
        with urllib.request.urlopen(url, context=ctx) as response, open(output_path, 'wb') as out_file:
            shutil.copyfileobj(response, out_file)
        print(f"Saved to {output_path}")
    except Exception as e:
        print(f"Failed to download {filename}: {e}")

def main():
    # Pacifico for Title (Bold Script)
    download_file(
        "https://github.com/google/fonts/raw/main/ofl/pacifico/Pacifico-Regular.ttf", 
        "Pacifico-Regular.ttf"
    )
    # Dancing Script for Body (Handwritten)
    download_file(
        "https://github.com/google/fonts/raw/main/ofl/dancingscript/DancingScript-Regular.ttf", 
        "DancingScript-Regular.ttf"
    )

if __name__ == "__main__":
    main()
