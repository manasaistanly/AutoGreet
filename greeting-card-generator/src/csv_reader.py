import pandas as pd
from typing import List, Dict
from pathlib import Path
from .utils import setup_logger

logger = setup_logger(__name__)

REQUIRED_COLUMNS = ['template_id', 'recipient_name', 'occasion', 'message', 'sender_name']

def load_greetings(csv_path: Path) -> List[Dict]:
    """
    Reads the input CSV file and validates required columns.
    Returns a list of dictionaries representing the rows.
    """
    if not csv_path.exists():
        logger.error(f"Input file not found: {csv_path}")
        return []

    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        logger.error(f"Failed to read CSV file: {e}")
        return []

    # Validate columns
    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        logger.error(f"Missing required columns in CSV: {missing_cols}")
        return []

    # Fill NaN with empty strings to avoid type issues
    df = df.fillna('')
    
    # Convert to list of dicts
    records = df.to_dict('records')
    logger.info(f"Successfully loaded {len(records)} records from {csv_path.name}")
    
    return records
