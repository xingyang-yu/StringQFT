def top_form_character(weights: tuple[int, ...], order: int) -> int:
    """Exponent of the diagonal generator on dz1 wedge ... wedge dzn."""
    if order < 2 or not weights:
        raise ValueError('finite cyclic order >=2 and nonempty weights required')
    return sum(weights) % order

calculate = top_form_character
