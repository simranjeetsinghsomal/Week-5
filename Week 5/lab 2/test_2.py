from reverse_string import reverse_string

def test_reverse_string_basic():
    assert reverse_string("hello") == "olleh"

def test_reverse_string_empty():
    assert reverse_string("") == ""

def test_reverse_string_single_char():
    assert reverse_string("a") == "a"

def test_reverse_string_palindrome():
    assert reverse_string("madam") == "madam"

def test_reverse_string_with_space():
    assert reverse_string("abc def") == "fed cba"