
import re

def is_palindrome(text):
    cleaned_text = re.sub(r"[^a-zA-Z0-9]", "", text). lower()
    return cleaned_text == cleaned_text[::-1]



