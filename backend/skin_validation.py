"""Heuristic image validation rules for the Skin AI backend."""


def classify_skin_pattern(
    skin_confidence: float,
    edge_density: float,
    texture_variance: float,
) -> str:
    """Classify an image pattern using calculated image metrics.

    Args:
        skin_confidence: Estimated proportion of skin-like colors.
        edge_density: Proportion of detected edges in the image.
        texture_variance: Laplacian variance measuring image texture.

    Returns:
        str: The detected pattern category, which is one of:
            skin, animal_pattern, object_pattern, no_skin_tones,
            limited_skin, or unclear.

    Note:
        These rules are heuristic and do not provide a medical diagnosis.
    """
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
