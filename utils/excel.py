import logging
import pandas as pd
from pathlib import Path

logger = logging.getLogger(__name__)

def read_movie_list(filepath: str) -> list[str]:
    df = pd.read_excel(filepath)
    return df["filmes"].dropna().tolist()

def append_to_excel(row_data: dict):
    output_path = Path("data/output.xlsx")

    try:
        if output_path.exists():
            df = pd.read_excel(output_path)
        else:
            df = pd.DataFrame()

        df = pd.concat([df, pd.DataFrame([row_data])], ignore_index=True)
        df.to_excel(output_path, index=False)
        logger.info(f"Appended data to {output_path.name}")

    except Exception as e:
        logger.error(f"Error writing Excel file: {e}")
