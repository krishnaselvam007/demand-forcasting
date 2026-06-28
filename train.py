from __future__ import annotations

import argparse

from src.data import DEFAULT_DATA_URL, load_dataset
from src.features import prepare_training_frame
from src.model import save_model, train_model


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train demand forecasting model")
    parser.add_argument("--data", default=DEFAULT_DATA_URL, help="CSV URL or local file path")
    parser.add_argument(
        "--model-path",
        default="models/forecast_model.joblib",
        help="Where to save trained model artifact",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    raw_df = load_dataset(args.data)
    training_df = prepare_training_frame(raw_df)

    artifact = train_model(training_df)
    model_path = save_model(artifact, args.model_path)

    print(f"Saved model: {model_path}")
    print(f"Metrics: {artifact['metrics']}")


if __name__ == "__main__":
    main()

