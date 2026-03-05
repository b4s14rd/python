from main import add

def test_string_input():
    assert add("1", "2") == "12"

def test_int_input():
    assert add(1, 2) == 3