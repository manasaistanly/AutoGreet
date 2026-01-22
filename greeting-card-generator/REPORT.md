# Project Report: Automated Greeting Card Generation System

## 1. System Architecture & Flow Diagram

The system follows a layered architecture aimed at modularity and scalability.

### Architecture Diagram
```mermaid
graph TD
    User[User / Client]
    
    subgraph "Stage 1: Batch Processing"
        CSV[CSV Input] --> Reader[CSV Reader]
        Reader --> Core[Card Generator Core]
        Tpl[Template Storage] --> Core
        Font[Font Loader] --> Core
        Core --> Renderer[Text Renderer]
        Core --> Resizer[Multi-Format Resizer]
        Resizer --> Disk[Output Directory]
    end
    
    subgraph "Stage 2: API Integration"
        API[FastAPI Endpoint] --> Validator[Pydantic Models]
        Validator --> Core
        Core --> Response[JSON Response]
    end
    
    User -->|Batch Mode| CSV
    User -->|Real-time| API
```

### Data Flow
1.  **Ingestion**: Data enters via CSV (Batch) or JSON (API).
2.  **Validation**: Input is validated against required schemas.
3.  **Composition**: `TextRenderer` calculates layout, wrapping, and font sizing.
4.  **Rendering**: `Pillow` draws text onto the selected Template.
5.  **Post-Processing**: `Resizer` creates Square, Portrait, and Landscape variations.
6.  **Output**: Files are saved to disk, and paths/status are returned.

---

## 2. Data Schemas

### 2.1 CSV Schema (Stage 1 - Input)
The system expects a standard comma-separated file (`.csv`).

| Column Name | Type | Description |
| :--- | :--- | :--- |
| `template_id` | String | Matches a folder name in `templates/` (e.g., "birthday") |
| `recipient_name` | String | Name of the person receiving the card |
| `occasion` | String | Title text (e.g., "Happy Birthday") |
| `message` | String | Main body message |
| `sender_name` | String | Signature name |

### 2.2 API Request Format (Stage 2 - JSON)
**Endpoint**: `POST /generate`

```json
{
  "template_id": "birthday",
  "recipient_name": "Rahul",
  "occasion": "Happy Birthday",
  "message": "Wishing you a fantastic day!",
  "sender_name": "Team Acme"
}
```

---

## 3 & 4. Implementation Details

- **Stage 1 (Open Source Pipeline)**:
    - Located in `src/image_generator.py`.
    - Uses **Pillow (PIL)** for all graphics operations.
    - Completely offline and local.
- **Stage 2 (API Implementation)**:
    - Located in `src/server.py`.
    - Built with **FastAPI**.
    - Wraps the Stage 1 core logic to provide real-time generation.

---

## 5. Sample Output
Sample outputs can be found in the `output/` directory.
- `output/square/birthday_Rahul_square.png`
- `output/square/birthday_Sara_square.png`

*(Screenshots or image embeds would go here in a visual report)*

---

## 6. Performance & Quality Comparison

| Feature | Stage 1: Local Batch (Open Source) | Stage 2: API-Based Integration |
| :--- | :--- | :--- |
| **Throughput** | **High**. Can process 1000s of rows per minute efficiently by avoiding network overhead. | **Medium**. Dependent on HTTP request overhead and concurrency limits. |
| **Latency** | **N/A**. User waits for entire batch. | **Low**. Immediate response (<200ms) for individual cards. |
| **Quality** | **Identical**. Uses the same underlying rendering engine. | **Identical**. Uses the same underlying rendering engine. |
| **Use Case** | Marketing campaigns, bulk employee greetings. | Website integration, "Send a Card" features, User-generated content. |
| **Cost** | 0 (Run on local hardware). | 0 (Self-hosted). Scales with server capacity. |

---

## 7. Documentation

### Setup Instructions
1.  **Install Python 3.10+**
2.  **Install Dependencies**: `pip install -r requirements.txt`
3.  **Run Batch Mode**: `python -m src.main`
4.  **Run API Mode**: `uvicorn src.server:app --reload`

### Libraries Used
- **Pillow 10.2**: The core image manipulation library. Chosen for its speed and maturity.
- **Pandas 2.2**: Robust CSV handling and data cleaning.
- **FastAPI**: Modern, high-performance web framework for Stage 2.
- **Pydantic**: Data validation for the API.

### Limitations
- **Text Layout**: Currently uses a "best fit" iterative approach. Complex text wrapping around shapes is not supported.
- **Emoji Support**: Limited by the underlying font's glyph support (basic TTF rendering).
- **Template Structure**: Requires manual `config.json` setup for x/y coordinates.

### Future Improvements
1.  **AI-Generated Text**: Integrate an LLM (e.g., Gemini API) to generate custom messages based on simple prompts.
2.  **Smart Layouts**: Use libraries like OpenCV to automatically detect "empty space" in templates for text placement.
3.  **Cloud Storage**: In Stage 2, upload generated images to S3/Cloud Storage and return URLs instead of local paths.
