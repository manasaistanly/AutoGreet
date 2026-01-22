import time
import sys
from pathlib import Path
from .utils import setup_logger, get_project_root
from .csv_reader import load_greetings
from .image_generator import CardGenerator

logger = setup_logger("AutoWatcher")

def watch_input():
    root_dir = get_project_root()
    input_csv = root_dir / "input" / "greetings.csv"
    
    logger.info(f"Watching {input_csv} for changes...")
    logger.info("Edit and save the CSV file to trigger generation.")
    
    last_mtime = 0
    
    # Initialize generator once
    generator = CardGenerator(
        root_dir / "templates",
        root_dir / "output",
        root_dir / "fonts"
    )

    while True:
        try:
            if input_csv.exists():
                mtime = input_csv.stat().st_mtime
                if mtime > last_mtime:
                    if last_mtime != 0: # Skip first check, or maybe not? Let's run on start if user wants
                        logger.info("Change detected! Generating cards...")
                        # Give file system a moment to finish writing
                        time.sleep(0.5)
                        
                        records = load_greetings(input_csv)
                        if records:
                            generator.process_batch(records)
                            logger.info("Done. Waiting for next change...")
                        else:
                            logger.warning("CSV is empty or invalid.")
                            
                    last_mtime = mtime
            
            time.sleep(1)
        except KeyboardInterrupt:
            logger.info("Stopping watcher.")
            sys.exit(0)
        except Exception as e:
            logger.error(f"Error: {e}")
            time.sleep(2)

if __name__ == "__main__":
    watch_input()
