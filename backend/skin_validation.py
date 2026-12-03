def classify_skin_pattern(
    skin_confidence: float,
    edge_density: float,
    texture_variance: float,
) -> str:
    if skin_confidence > 0.25 and edge_density < 0.1:
        return "skin"

    if edge_density > 0.15 and skin_confidence < 0.1:
        return "animal_pattern"

    if texture_variance > 1000 or edge_density > 0.2:
        return "object_pattern"

    if skin_confidence < 0.1:
        return "no_skin_tones"

    if skin_confidence < 0.2:
        return "limited_skin"

    return "unclear"
