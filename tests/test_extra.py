from tally.extra import double


def test_each_value_is_doubled():
    assert double([1, 2]) == [2, 4]
