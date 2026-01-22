import sys
from pathlib import Path
from .utils import setup_logger, get_project_root
from .csv_reader import load_greetings
from .image_generator import CardGenerator

def main():
    logger = setup_logger()
    root_dir = get_project_root()
    
    # Define paths
    input_csv = root_dir / "input" / "greetings.csv"
    templates_dir = root_dir / "templates"
    output_dir = root_dir / "output"
    fonts_dir = root_dir / "fonts"

    logger.info("Starting Greeting Card Generator...")
    logger.info(f"Root Directory: {root_dir}")

    # Load Data
    records = load_greetings(input_csv)
    if not records:
        logger.error("No records found or failed to load CSV. Exiting.")
        sys.exit(1)

    # Initialize Generator
    generator = CardGenerator(templates_dir, output_dir, fonts_dir)
    
    # Process
    try:
        generator.process_batch(records)
    except Exception as e:
        logger.critical(f"Fatal error during batch processing: {e}")
        sys.exit(1)

    logger.info("Processing finished successfully.")

if __name__ == "__main__":
    main()
