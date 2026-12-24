from attendance import record_attendance


def test_record_attendance_creates_header_and_normalizes_name(tmp_path):
    output = tmp_path / "attendance.csv"
    record_attendance("  Ada   Lovelace ", output)
    assert output.read_text(encoding="utf-8").count("Ada Lovelace") == 1
    assert output.read_text(encoding="utf-8").startswith("name,timestamp_utc")


def test_record_attendance_rejects_blank_name(tmp_path):
    import pytest

    with pytest.raises(ValueError):
        record_attendance("   ", tmp_path / "attendance.csv")
