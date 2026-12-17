import pandas as pd

def validate_submission(df: pd.DataFrame, expected_rows: int) -> None:
    assert list(df.columns) == ["ID", "target"]
    assert len(df) == expected_rows
    assert df.isna().sum().sum() == 0

def test_valid_submission() -> None:
    sub = pd.DataFrame({"ID": ["id_1", "id_2"], "target": [0.12, 0.89]})
    validate_submission(sub, expected_rows=2)