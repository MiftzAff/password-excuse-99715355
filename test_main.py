from main import LINE

def test_line():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip()
    assert "Biscuit" in LINE
