from lich_lay_hang import upper_position, book


def test_upper_position_empty_and_equal():
    assert upper_position([], "09:00") == 0
    assert upper_position(["09:00", "09:00"], "09:00") == 2


def test_upper_position_before_and_after_all():
    assert upper_position(["08:00", "09:00"], "07:30") == 0
    assert upper_position(["08:00", "09:00"], "11:00") == 2


def test_book_equal_time_goes_after_existing():
    slots = [("09:00", "A"), ("09:00", "B"), ("10:30", "C")]
    assert book(slots, "09:00", "D") == 2
    assert slots == [("09:00", "A"), ("09:00", "B"), ("09:00", "D"), ("10:30", "C")]


def test_book_last_equal_and_empty_schedule():
    slots = [("10:30", "A")]
    assert book(slots, "10:30", "B") == 1
    assert slots == [("10:30", "A"), ("10:30", "B")]
    empty = []
    assert book(empty, "08:00", "X") == 0
    assert empty == [("08:00", "X")]
