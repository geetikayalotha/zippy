from burstiness import calc_burstiness


def test_empty_sample_is_zero_not_nan():
    chars, words = calc_burstiness("")
    assert chars == (0.0, 0.0)
    assert words == (0.0, 0.0)


def test_single_sentence_has_zero_spread():
    chars, words = calc_burstiness("one short sentence")
    assert chars == (0.0, 0.0)
    assert words == (0.0, 0.0)
