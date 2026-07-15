import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Ground-truth values for the access.log shipped in the environment:
# 6 non-empty lines, 3 distinct IPs (192.168.0.1, 192.168.0.2, 10.0.0.5),
# /index.html requested 3x (most frequent).
EXPECTED_TOTAL = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load():
    assert REPORT.exists(), "no report file found at /app/report.json"
    text = REPORT.read_text().strip()
    assert text, "/app/report.json is empty"
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise AssertionError(f"/app/report.json is not valid JSON: {e}")
    assert isinstance(data, dict), "/app/report.json must contain a JSON object"
    return data


def test_criterion_1_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a valid JSON object."""
    _load()


def test_criterion_2_total_requests():
    """Criterion 2: integer key total_requests counts non-empty request lines."""
    data = _load()
    assert "total_requests" in data, "missing key: total_requests"
    assert data["total_requests"] == EXPECTED_TOTAL, (
        f"expected total_requests == {EXPECTED_TOTAL}, got {data['total_requests']!r}"
    )


def test_criterion_3_unique_ips():
    """Criterion 3: integer key unique_ips counts distinct client IP addresses."""
    data = _load()
    assert "unique_ips" in data, "missing key: unique_ips"
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips == {EXPECTED_UNIQUE_IPS}, got {data['unique_ips']!r}"
    )


def test_criterion_4_top_path():
    """Criterion 4: string key top_path is the most frequently requested path."""
    data = _load()
    assert "top_path" in data, "missing key: top_path"
    assert data["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path == {EXPECTED_TOP_PATH!r}, got {data['top_path']!r}"
    )
