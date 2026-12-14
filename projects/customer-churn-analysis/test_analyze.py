import pandas as pd
import pytest

from analyze import analyze, load_data


def test_sample_analysis_writes_expected_outputs(tmp_path):
    result = analyze(load_data(None), tmp_path)
    assert result["customers_analyzed"] == 12
    assert 0 <= result["churn_rate_percent"] <= 100
    assert (tmp_path / "churn_by_contract.png").is_file()
    assert (tmp_path / "churn_by_tenure.csv").is_file()


def test_missing_columns_are_reported(tmp_path):
    source = tmp_path / "bad.csv"
    pd.DataFrame({"customer_id": ["C1"]}).to_csv(source, index=False)
    with pytest.raises(ValueError, match="missing required columns"):
        load_data(str(source))


def test_empty_cleaned_data_is_rejected(tmp_path):
    frame = pd.DataFrame({
        "customer_id": ["C1"], "tenure_months": ["unknown"],
        "contract_type": ["Monthly"], "monthly_charges": [500], "churn": ["Yes"],
    })
    with pytest.raises(ValueError, match="No valid customer rows"):
        analyze(frame, tmp_path)
