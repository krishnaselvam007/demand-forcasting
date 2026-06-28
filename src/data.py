from __future__ import annotations

from pathlib import Path

import pandas as pd

DEFAULT_DATA_URL = (
    "https://raw.githubusercontent.com/krishnaselvam007/Guvi-assignment/main/"
    "demand_forcasting_proj2.csv"
)


def load_dataset(source: str = DEFAULT_DATA_URL, cache_path: str | None = "data/demand_forecasting.csv") -> pd.DataFrame:
    """Load dataset from URL or local file and optionally cache it."""
    df = pd.read_csv(source)
    if cache_path:
        path = Path(cache_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(path, index=False)
    return df

