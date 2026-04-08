import os
import shutil
from datetime import datetime
from pathlib import Path
from utils.logger import logger

class FileOrganizer:
    def __init__(self, organized_path, categories):
        self.organized_path = Path(organized_path)
        self.categories = categories
        self.ensure_dirs()

    def ensure_dirs(self):
        """Create category directories if they don't exist"""
        self.organized_path.mkdir(parents=True, exist_ok=True)
        for category in self.categories.keys():
            (self.organized_path / category).mkdir(exist_ok=True)
        (self.organized_path / "Others").mkdir(exist_ok=True)

    def get_category(self, extension):
        """Determine category based on file extension"""
        extension = extension.lower()
        for category, extensions in self.categories.items():
            if extension in extensions:
                return category
        return "Others"

    def organize_file(self, file_path):
        """Move a single file to its categorized folder"""
        file_path = Path(file_path)
        if not file_path.is_file():
            return

        extension = file_path.suffix
        category = self.get_category(extension)
        dest_dir = self.organized_path / category
        dest_path = dest_dir / file_path.name

        # Handle duplicates
        if dest_path.exists():
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            dest_path = dest_dir / f"{file_path.stem}_{timestamp}{file_path.suffix}"

        try:
            shutil.move(str(file_path), str(dest_path))
            logger.info(f"Organized: {file_path.name} -> {category}")
            return True
        except Exception as e:
            logger.error(f"Failed to move {file_path.name}: {e}")
            return False

    def scan_and_organize(self, watch_path):
        """Scan a directory and organize all files in it"""
        watch_path = Path(watch_path)
        if not watch_path.exists():
            logger.error(f"Watch path does not exist: {watch_path}")
            return

        logger.info(f"Scanning directory: {watch_path}")
        count = 0
        for item in watch_path.iterdir():
            if item.is_file():
                if self.organize_file(item):
                    count += 1
        
        logger.info(f"Scan complete. Organized {count} files.")
