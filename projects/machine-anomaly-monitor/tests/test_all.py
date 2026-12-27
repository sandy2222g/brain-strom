from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _parse_report_rows() -> list[dict[str, str]]:
    lines = [line.strip() for line in (ROOT / "REPORT.md").read_text(encoding="utf-8").splitlines()]
    table_lines = [line for line in lines if line.startswith("|") and line.endswith("|")]
    headers = [cell.strip() for cell in table_lines[0].strip("|").split("|")]
    rows: list[dict[str, str]] = []
    for line in table_lines[2:]:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        rows.append(dict(zip(headers, cells, strict=True)))
    return rows


def test_docs_exist_and_non_empty():
    for name in ("README.md", "REPORT.md"):
        path = ROOT / name
        assert path.is_file()
        assert path.read_text(encoding="utf-8").strip()


def test_report_has_expected_project_counts():
    rows = _parse_report_rows()
    assert len(rows) == 18
    pushed = [r for r in rows if r["pushed"] == "yes"]
    not_pushed = [r for r in rows if r["pushed"] == "no"]
    assert len(pushed) == 17
    assert len(not_pushed) == 1
    assert not_pushed[0]["project"] == "Perishable Stock Planner"


def test_pushed_rows_have_branch_and_passing_tests():
    rows = _parse_report_rows()
    for row in rows:
        if row["pushed"] == "yes":
            assert row["branch"] and row["branch"] != "(none)"
            assert row["tests"].endswith("pass")
