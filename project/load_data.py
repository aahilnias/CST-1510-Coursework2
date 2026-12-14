
from pathlib import Path

from app_model.db import connect_database
from app_model.records import load_csv


csv_path = Path(__file__).parent / "DATA" / "nba.csv"


conn = connect_database()

total = load_csv(conn, csv_path)

conn.close()

print(f"Successfully loaded {total} records!")
