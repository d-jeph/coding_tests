"""
Determine whether a string is a palindrome, ignoring non-alphanumeric characters and case. Examples:

Input: Do geese see God? Output: True

Input: Was it a car or a cat I saw? Output: True

Input: A brown fox jumping over Output: False
"""


def is_palindrome(s: str) -> bool:
    """
    The time complexity is O(N)
    The space complexity is O(N) cos of the filter step
    """
    # WRITE YOUR BRILLIANT CODE HERE
    s = "".join(filter(str.isalnum, s.lower()))
    l, r = 0, len(s) - 1

    while l < r:
        if s[l] != s[r]:
            return False
        l += 1
        r -= 1

    return True


def is_palindrome_2(s: str) -> bool:
    """
    The time complexity is O(N)
    The space complexity is O(1)
    """
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():  # Note 1, 2
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():  # ignore case
            return False
        l += 1
        r -= 1
    return True


def is_palindrome_3(self, s: str) -> bool:
    s = "".join(filter(str.isalnum, s)).lower()
    return s == s[::-1]
