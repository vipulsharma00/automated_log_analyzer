import os
import logging

# Configure basic logging for our application
# This tells Python to print WARNING and ERROR messages to the terminal
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def read_file_safely(file_path):
    """
    Safely opens and reads a file line by line.
    Yields lines one by one to save memory (Generator).
    """
    if not os.path.exists(file_path):
        logging.error(f"File not found: {file_path}")
        return []
    
    try:
        # 'with' statement automatically closes the file after reading
        # encoding='utf-8' prevents crash when reading special characters
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                # yield creates a 'generator'. Instead of loading a 10GB file 
                # into RAM all at once, it loads 1 line at a time.
                yield line.strip()
    except PermissionError:
        logging.error(f"Permission denied to read file: {file_path}")
        return []
    except Exception as e:
        logging.error(f"An unexpected error occurred while reading {file_path}: {e}")
        return []
