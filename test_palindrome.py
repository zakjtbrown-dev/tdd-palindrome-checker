from palindrome import is_palindrome

def test_simple_palindrome():
    assert is_palindrome("racecar") is True
    
def test_non_palindrome():
    assert is_palindrome("hello") is False

def test_ignores_capital_letters():
    assert is_palindrome("Racecar") is True

def test_ignores_spaces_and_captial_letters():
    assert is_palindrome("A man, a plan, a canal: Panama") is True

def test_empty_string_ispalindrome():
    assert is_palindrome("") is True
    
        

