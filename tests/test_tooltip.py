from traycore.tooltip import sanitize_tooltip

def test_tooltip_length():
    assert len(sanitize_tooltip("x" * 500)) == 127

def test_tooltip_normalization():
    assert sanitize_tooltip("A\nB") == "A B"