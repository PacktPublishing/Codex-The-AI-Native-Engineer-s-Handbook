from legacy_pricing import legacy_price

# Characterization test: pin current behavior before any change.
def test_legacy_discount_rounding_is_preserved():
    # We do not know why it rounds this way. We know it does.
    # This test fails if a cleanup changes that behavior.
    assert legacy_price(100, discount=0.1) == 89.99  # not 90.00
