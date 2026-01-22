from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import shutil
import csv
import io
from pathlib import Path

from .image_generator import CardGenerator
from .utils import get_project_root, setup_logger

logger = setup_logger("WebServer")

app = FastAPI(title="Greeting Card Generator Web App")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup Paths
root_dir = get_project_root()
static_dir = Path(__file__).parent / "static"
output_dir = root_dir / "output"

# Generator Instance (Singleton)
generator = CardGenerator(
    templates_dir=root_dir / "templates",
    output_dir=output_dir,
    fonts_dir=root_dir / "fonts"
)

# 1. API Endpoints
# ... (existing imports)
from fastapi import Form # Import Form

# ... (existing setup)

@app.get("/api/templates")
async def list_templates():
    """Returns a list of available template IDs."""
    if not generator.templates_dir.exists():
        return []
    # List subdirectories that contain config.json
    templates = [
        d.name for d in generator.templates_dir.iterdir() 
        if d.is_dir() and (d / "config.json").exists()
    ]
    return sorted(templates)

@app.post("/api/upload-csv")
async def upload_csv(
    file: UploadFile = File(...), 
    force_template: str = Form(None)
):
    """
    Receives a CSV file and optional template override.
    """
    logger.info(f"Received file: {file.filename}, Template Override: {force_template}")
    
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a CSV.")

    try:
        content = await file.read()
        decoded = content.decode('utf-8')
        csv_reader = csv.DictReader(io.StringIO(decoded))
        records = list(csv_reader)
        
        if not records:
            return {"status": "empty", "images": []}
            
        logger.info(f"Processing {len(records)} records...")
        
        generated_files = []
        
        for record in records:
            # Apply Override if selected
            if force_template and force_template != "use_csv":
                record['template_id'] = force_template
            
            # Validation: specific logic to skip check if we just set it? 
            # no, image_generator checks existance.
            
            if 'template_id' in record and 'recipient_name' in record:
                try:
                    generator._process_single(record)
                    
                    # Predict filenames
                    from .utils import sanitize_filename
                    tid = sanitize_filename(record['template_id'])
                    rec = sanitize_filename(record['recipient_name'])
                    
                    generated_files.append(f"/images/square/{tid}_{rec}_square.png")
                    generated_files.append(f"/images/portrait/{tid}_{rec}_portrait.png")
                    generated_files.append(f"/images/landscape/{tid}_{rec}_landscape.png")
                except Exception as rec_err:
                    logger.warning(f"Skipping record {record}: {rec_err}")

        return {
            "status": "success",
            "count": len(records),
            "images": generated_files
        }

    except Exception as e:
        logger.error(f"Processing failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# 2. Serve Generated Images
# Mount output directory to /images
app.mount("/images", StaticFiles(directory=str(output_dir)), name="images")

# 3. Serve Frontend
# Mount src/static to root /
app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
