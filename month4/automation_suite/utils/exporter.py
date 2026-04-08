import pandas as pd
import json
import csv
from pathlib import Path
from utils.logger import logger

class DataExporter:
    @staticmethod
    def to_csv(data, filename, directory='data'):
        """Export list of dictionaries to CSV"""
        try:
            df = pd.DataFrame(data)
            path = Path(directory)
            path.mkdir(parents=True, exist_ok=True)
            full_path = path / f"{filename}.csv"
            df.to_csv(full_path, index=False)
            logger.info(f"Data exported to CSV: {full_path}")
            return str(full_path)
        except Exception as e:
            logger.error(f"Error exporting to CSV: {e}")
            return None

    @staticmethod
    def to_json(data, filename, directory='data'):
        """Export list of dictionaries to JSON"""
        try:
            path = Path(directory)
            path.mkdir(parents=True, exist_ok=True)
            full_path = path / f"{filename}.json"
            with open(full_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            logger.info(f"Data exported to JSON: {full_path}")
            return str(full_path)
        except Exception as e:
            logger.error(f"Error exporting to JSON: {e}")
            return None

    @staticmethod
    def to_excel(data, filename, directory='data'):
        """Export list of dictionaries to Excel"""
        try:
            df = pd.DataFrame(data)
            path = Path(directory)
            path.mkdir(parents=True, exist_ok=True)
            full_path = path / f"{filename}.xlsx"
            df.to_excel(full_path, index=False)
            logger.info(f"Data exported to Excel: {full_path}")
            return str(full_path)
        except Exception as e:
            logger.error(f"Error exporting to Excel: {e}")
            return None
