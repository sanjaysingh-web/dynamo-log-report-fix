import json
from pathlib import Path


def test_total_requests():
    """1. The report correctly counts the total number of requests."""
    assert Path("/app/report.json").exists(), "no report.json found"
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, "total_requests should be 6"


def test_unique_ips():
    """2. The report correctly counts the unique client IPs."""
    assert Path("/app/report.json").exists(), "no report.json found"
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, "unique_ips should be 3"


def test_top_path():
    """3. The report correctly identifies the most popular page."""
    assert Path("/app/report.json").exists(), "no report.json found"
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", "top_path should be /index.html"
