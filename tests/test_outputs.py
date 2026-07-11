# from pathlib import Path


# def test_report_exists():
#     """The agent produced a report file."""
#     assert Path("/app/report.json").exists(), "no report.json found"


# def test_report_nonempty():
#     """The report file is not empty."""
#     assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


import json
import re
from collections import Counter
from pathlib import Path


def _expected_values():
    """Independently recompute the expected report values from access.log."""
    paths, ips, total = Counter(), set(), 0
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_valid_json():
    """report.json parses as valid JSON with the required keys."""
    data = json.loads(Path("/app/report.json").read_text())
    assert {"total_requests", "unique_ips", "top_path"} <= data.keys(), \
        "report.json is missing required keys"


def test_total_requests_correct():
    """total_requests matches the actual number of non-empty log lines."""
    expected_total, _, _ = _expected_values()
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == expected_total, \
        f"expected total_requests={expected_total}, got {data['total_requests']}"


def test_unique_ips_correct():
    """unique_ips matches the actual count of distinct client IPs."""
    _, expected_unique_ips, _ = _expected_values()
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == expected_unique_ips, \
        f"expected unique_ips={expected_unique_ips}, got {data['unique_ips']}"


def test_top_path_correct():
    """top_path matches the most frequently requested path."""
    _, _, expected_paths = _expected_values()
    expected_top = expected_paths.most_common(1)[0][0]
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == expected_top, \
        f"expected top_path={expected_top}, got {data['top_path']}"