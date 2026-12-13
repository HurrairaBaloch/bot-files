import pytest
from pager import paginate

USERS = list(range(1, 26))

def test_first_page_starts_at_one():
    assert paginate(USERS, 1)[0] == 1

def test_last_page_is_partial():
    assert paginate(USERS, 3) == [21, 22, 23, 24, 25]

def test_page_zero_is_rejected():
    with pytest.raises(ValueError):
        paginate(USERS, 0)
