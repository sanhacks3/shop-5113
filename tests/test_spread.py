from app.spread import spread


def test_spread_empty_list_returns_none():
    assert spread([]) is None


def test_spread_single_item():
    assert spread([5]) == 0


def test_spread_multiple_items():
    assert spread([1, 7, 3]) == 6


def test_spread_negative_numbers():
    assert spread([-5, -1, -3]) == 4
