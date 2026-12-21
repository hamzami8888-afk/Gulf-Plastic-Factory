from pathlib import Path

import pandas as pd


DATA_DIR = Path(__file__).resolve().parent
INPUT_FILES = [
    "PLC_01_08_Oct_2026.csv",
    "PLC_02_08_Oct_2026.csv",
    "PLC_03_08_Oct_2026.csv",
    "PLC_04_08_Oct_2026.csv",
]
COLUMNS = [
    "Date",
    "Time",
    "PLC_ID",
    "Production_Qty",
    "Good_Qty",
    "Reject_Qty",
    "Target_Qty",
    "Downtime_Min",
    "Cycle_Time_Sec",
]


frames = []
for filename in INPUT_FILES:
    path = DATA_DIR / filename
    if not path.exists() and filename == "PLC_01_08_Oct_2026.csv":
        alternate_path = DATA_DIR / "PLC_01_08_Oct_2026-selected-columns.csv"
        if alternate_path.exists():
            path = alternate_path

    if not path.exists():
        raise FileNotFoundError(f"Required input CSV not found: {path}")

    frame = pd.read_csv(path, sep=None, engine="python", usecols=COLUMNS)
    valid_dates = pd.to_datetime(frame["Date"], errors="coerce").notna()
    frames.append(frame.loc[valid_dates])

df = pd.concat(frames, ignore_index=True)
df["Reject_Rate"] = df["Reject_Qty"] / df["Production_Qty"]
df["Target_Achievement"] = df["Production_Qty"] / df["Target_Qty"]
df["Downtime_Hours"] = df["Downtime_Min"] / 60

print(df.head())
print(df.describe())

output_path = DATA_DIR / "Gulf_Plastic_Factory.csv"
df.to_csv(output_path, index=False)
