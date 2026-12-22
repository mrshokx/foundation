def is_palindrome(text: str) -> bool:
    if text[0]==text[-1]:
        return True
    else:
        return False

print(is_palindrome("level"))      # Output: True
print(is_palindrome("hello"))      # Output: False
print(is_palindrome("madam"))      # Output: True