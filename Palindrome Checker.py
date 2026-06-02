def is_palindrome(text):
    text = text.replace(" ", "").lower()
    return text == text[::-1]

print(is_palindrome("level"))
print(is_palindrome("Hello"))
print(is_palindrome("racecar"))
print(is_palindrome("A man a plan a canal Panama"))