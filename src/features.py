from __future__ import annotations

import pandas as pd

FEATURE_COLUMNS = ["item", "month", "quarter"]
TARGET_COLUMN = "sales"


def prepare_training_frame(raw_df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate all stores at item-month level with calendar features."""
    df = raw_df.copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])

    df["month"] = df["date"].dt.month
    df["quarter"] = ((df["month"] - 1) // 3) + 1

    grouped = (
        df.groupby(["item", "month", "quarter"], as_index=False)["sales"]
        .sum()
        .sort_values(["item", "month"])
    )
    return grouped


def future_feature_frame(item: int, start_month: int, periods: int = 3) -> pd.DataFrame:
    """Build feature rows for future months for a single item."""
    rows = []
    for step in range(periods):
        month = ((start_month - 1 + step) % 12) + 1
        quarter = ((month - 1) // 3) + 1
        rows.append({"item": item, "month": month, "quarter": quarter})
    return pd.DataFrame(rows, columns=FEATURE_COLUMNS)

