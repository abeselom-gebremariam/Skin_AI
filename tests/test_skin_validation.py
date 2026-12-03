from backend.skin_validation import classify_skin_pattern


def test_accepts_skin_pattern():
    assert classify_skin_pattern(0.65, 0.05, 100) == "skin"


def test_rejects_animal_pattern():
    assert classify_skin_pattern(0.05, 0.18, 200) == "animal_pattern"


def test_detects_object_pattern():
    assert classify_skin_pattern(0.40, 0.30, 1500) == "object_pattern"


def test_detects_no_skin_tones():
    assert classify_skin_pattern(0.05, 0.05, 100) == "no_skin_tones"


def test_detects_limited_skin():
    assert classify_skin_pattern(0.15, 0.05, 100) == "limited_skin"


def test_detects_unclear_pattern():
    assert classify_skin_pattern(0.22, 0.05, 100) == "unclear"


def test_skin_confidence_boundary():
    assert classify_skin_pattern(0.25, 0.05, 100) == "unclear"


def test_edge_density_boundary():
    assert classify_skin_pattern(0.65, 0.10, 100) == "unclear"
