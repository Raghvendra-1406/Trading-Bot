from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

OUTPUT_CSV_DIR = BASE_DIR / "outputs" / "csv"
OUTPUT_CHARTS_DIR = BASE_DIR / "outputs" / "charts"

TRADER_DATA_PATH = RAW_DATA_DIR / "historical_trader_data.csv"
SENTIMENT_DATA_PATH = RAW_DATA_DIR / "fear_greed_index.csv"

CLEANED_TRADER_PATH = PROCESSED_DATA_DIR / "cleaned_trader_data.csv"
MERGED_DATA_PATH = PROCESSED_DATA_DIR / "merged_data.csv"

SENTIMENT_ORDER = ["Fear", "Extreme Fear", "Neutral", "Greed", "Extreme Greed"]