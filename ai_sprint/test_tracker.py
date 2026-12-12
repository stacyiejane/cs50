from pathlib import Path

from tracker_cli import save_log


def test_save_log(tmp_path: Path) -> None:
    fake_file = tmp_path / "test_logs.json"
    logs = save_log("AI", 45, log_file=fake_file)

    assert len(logs) == 1
    assert logs[0]["topic"] == "AI"
    assert fake_file.exists()