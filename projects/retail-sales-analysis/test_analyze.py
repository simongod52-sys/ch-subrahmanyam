from pathlib import Path

import pandas as pd
import pytest

from analyze import analyze, load_data


def test_sample_analysis_writes_expected_outputs(tmp_path):
    result = analyze(load_data(None), tmp_path)
    assert result["rows_analyzed"] == 6
    assert result["total_revenue"] > 0
    assert (tmp_path / "monthly_revenue.png").is_file()
    assert (tmp_path / "revenue_by_product.csv").is_file()
    assert (tmp_path / "summary.txt").is_file()


def test_missing_columns_are_reported(tmp_path):
    source = tmp_path / "bad.csv"
    pd.DataFrame({"date": ["2026-01-01"]}).to_csv(source, index=False)
    with pytest.raises(ValueError, match="missing required columns"):
        load_data(str(source))


def test_empty_cleaned_data_is_rejected(tmp_path):
    frame = pd.DataFrame({
        "date": ["not-a-date"], "product": ["A"], "category": ["X"],
        "region": ["South"], "quantity": [1], "unit_price": [10],
    })
    with pytest.raises(ValueError, match="No valid sales rows"):
        analyze(frame, tmp_path)
