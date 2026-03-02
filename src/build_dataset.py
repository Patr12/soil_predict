"""
Merge raw competition data with external feature tables to create
model-ready training and test datasets.

Run:
    python -m src.build_dataset
"""

from __future__ import annotations

from typing import List

import pandas as pd

from . import config


EXTERNAL_SOURCES: List[str] = ["sentinel2", "chirps", "worldclim"]


def load_raw(split: str) -> pd.DataFrame:
    if split not in {"train", "test"}:
        raise ValueError("split must be 'train' or 'test'")
    path = config.TRAIN_FILE if split == "train" else config.TEST_FILE
    df = pd.read_csv(path)
    if config.DATE_COL in df.columns:
        df[config.DATE_COL] = pd.to_datetime(df[config.DATE_COL])
    return df


def load_external(split: str) -> pd.DataFrame:
    """Load and merge all available external feature CSVs for a split."""
    merged: pd.DataFrame | None = None

    for src in EXTERNAL_SOURCES:
        path = config.EXTERNAL_DIR / f"{src}_{split}.csv"
        if not path.exists():
            continue
        df = pd.read_csv(path)
        if config.ID_COL not in df.columns:
            raise KeyError(
                f"{config.ID_COL} not found in {path}. "
                "Each external features file must contain the ID column."
            )
        merged = df if merged is None else merged.merge(df, on=config.ID_COL, how="left")

    if merged is None:
        # No external features found; return an empty frame with ID only
        return pd.DataFrame(columns=[config.ID_COL])

    return merged


def main() -> None:
    config.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    for split in ("train", "test"):
        print(f"Building processed {split} dataset...")
        raw_df = load_raw(split)
        ext_df = load_external(split)

        if ext_df.empty:
            print(f"No external features found for {split}; using raw data only.")
            full_df = raw_df
        else:
            full_df = raw_df.merge(ext_df, on=config.ID_COL, how="left")

        out_path = config.PROCESSED_DIR / f"{split}_with_features.csv"
        full_df.to_csv(out_path, index=False)
        print(f"Saved {split} dataset with features to {out_path}")


if __name__ == "__main__":  # pragma: no cover - script entry point
    main()

