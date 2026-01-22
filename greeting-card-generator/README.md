# Automated Greeting Card Generation System

A production-ready python system for generating personalized greeting cards in bulk.

> **See [REPORT.md](./REPORT.md) for System Architecture, Schema Definitions, and Performance Comparison.**

## Features
- **Batch Processing**: Configurable via CSV input.
- **Dynamic Text**: Handles font sizing, wrapping, and alignment automatically.
- **Multi-Format Output**: Generates Square (1080x1080), Portrait (1080x1350), and Landscape (1200x628) formats.
- **Extensible**: Modular architecture ready for API integration.

## Installation

1.  **Prerequisites**: Python 3.10+
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Prepare Input**:
    - Place your CSV file in `input/greetings.csv`.
    - Ensure it has columns: `template_id, recipient_name, occasion, message, sender_name`.

2.  **Prepare Templates**:
    - Create a folder in `templates/` matching your `template_id` (e.g., `templates/birthday/`).
    - Add `template.png` (recommend 1080x1080).
    - Add `config.json` defining text positions.

3.  **Run Generator**:
    ```bash
    python -m src.main
    ```

4.  **Check Output**:
    - Generated images will be in `output/square`, `output/portrait`, and `output/landscape`.

## Configuration (`config.json`)
Example structure:
```json
{
    "recipient_name": {
        "x": 0,
        "y": 480,
        "max_width": 1080,
        "max_height": 150,
        "font_color": "#333333",
        "default_font_size": 100,
        "align": "center"
    }
}
```

## Stage 2: API Integration (Design)
The project is structured to support a FastAPI backend.
- `src/server.py` contains the reference implementation for the API.
- To use it:
  1. `pip install fastapi uvicorn pydantic`
  2. Run `uvicorn src.server:app --reload`
  3. POST to `/generate` with JSON body.

## Project Structure
```
greeting-card-generator/
├── templates/          # Template images and configs
├── fonts/              # Custom font files
├── input/              # Input CSV files
├── output/             # Generated images categorized by size
├── src/                # Source code
│   ├── csv_reader.py   # Data ingestion
│   ├── text_renderer.py# Text layout engine
│   ├── resizer.py      # Image resizing logic
│   ├── image_generator.py # Pipeline orchestration
│   └── main.py         # Entry point
└── requirements.txt
```
