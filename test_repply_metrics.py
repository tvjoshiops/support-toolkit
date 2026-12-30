from reply_metrics import summarise

CSV = """ticket_id,created_at,first_reply_at
1,2026-01-01T09:00:00,2026-01-01T11:00:00
2,2026-01-01T09:00:00,2026-01-03T09:00:00
"""


def test_summarise(tmp_path):
    path = tmp_path / "tickets.csv"
    path.write_text(CSV)
    median_hours, within_24h = summarise(path)
    assert median_hours == 25.0
    assert within_24h == 50.0
