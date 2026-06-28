from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

from src.features import FEATURE_COLUMNS, TARGET_COLUMN


ModelArtifact = dict[str, Any]


def train_model(df: pd.DataFrame, random_state: int = 42) -> ModelArtifact:
    """Train a baseline random forest regressor and return model + metrics."""
    x = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=random_state
    )

    model = RandomForestRegressor(
        n_estimators=300,
        max_depth=8,
        random_state=random_state,
    )
    model.fit(x_train, y_train)

    y_pred = model.predict(x_test)
    metrics = {
        "r2": float(r2_score(y_test, y_pred)),
        "mae": float(mean_absolute_error(y_test, y_pred)),
    }

    return {
        "model": model,
        "feature_columns": FEATURE_COLUMNS,
        "target": TARGET_COLUMN,
        "metrics": metrics,
    }


def save_model(artifact: ModelArtifact, model_path: str = "models/forecast_model.joblib") -> Path:
    path = Path(model_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(artifact, path)
    return path


def load_model(model_path: str = "models/forecast_model.joblib") -> ModelArtifact:
    return joblib.load(model_path)


def predict_sales(artifact: ModelArtifact, feature_df: pd.DataFrame) -> list[float]:
    model = artifact["model"]
    preds = model.predict(feature_df[artifact["feature_columns"]])
    return [float(x) for x in preds]

