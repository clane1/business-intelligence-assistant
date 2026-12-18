"""Shared sample-dataset loading for the Clarity upload workflows."""

from pathlib import Path

import pandas as pd

from backend.csv_loader import (
    CsvFormatError,
    load_expenses_csv,
    load_inventory_csv,
    load_sales_csv,
)


SAMPLE_FILES = {
    "Sales": "data/sales/sales_messy_1000.csv",
    "Inventory": "data/inventory/inventory_messy_100.csv",
    "Expenses": "data/expenses/expenses_messy_100.csv",
}

_LOADERS = {
    "Sales": load_sales_csv,
    "Inventory": load_inventory_csv,
    "Expenses": load_expenses_csv,
}


class SampleDataError(ValueError):
    """Raised when a bundled sample cannot be loaded."""


def load_sample_data(dataset_type: str) -> tuple[pd.DataFrame, str]:
    """Load a bundled sample with the same CSV loader used by uploads."""
    if dataset_type not in SAMPLE_FILES:
        raise SampleDataError(f"No sample data is configured for {dataset_type}.")

    repository_root = Path(__file__).resolve().parents[1]
    sample_path = repository_root / SAMPLE_FILES[dataset_type]

    try:
        dataframe = _LOADERS[dataset_type](
            sample_path,
            delimiter=",",
            headers_included=True,
        )
    except (CsvFormatError, OSError, UnicodeDecodeError) as error:
        raise SampleDataError(f"Could not load the sample data: {error}") from error

    return dataframe, sample_path.name
