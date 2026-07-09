import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_exists_and_is_valid_json():
    """Verifies success criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT_PATH.exists(), "report.json was not created"
    assert isinstance(load_report(), dict), "report.json must contain a JSON object"


def test_total_requests():
    """Verifies success criterion 2: total_requests is exactly 6."""
    report = load_report()
    assert report.get("total_requests") == 6


def test_unique_ips():
    """Verifies success criterion 3: unique_ips is exactly 3."""
    report = load_report()
    assert report.get("unique_ips") == 3


def test_path_counts():
    """Verifies success criterion 4: path_counts exactly matches the expected path counts."""
    report = load_report()
    assert report.get("path_counts") == {
        "/about.html": 2,
        "/api/login": 1,
        "/index.html": 3,
    }


def test_top_path():
    """Verifies success criterion 5: top_path is exactly /index.html."""
    report = load_report()
    assert report.get("top_path") == "/index.html"
