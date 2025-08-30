"""
Find the length of the longest substring of a given string without repeating characters.

Input: abccabcabcc

Output: 3

Time Complexity: O(n)

Space Complexity: O(n)
"""


def longest_substring_without_repeating_characters(s: str) -> int:
    # WRITE YOUR BRILLIANT CODE HERE
    left = 0
    char_set = set()
    max_len = 0
    window_len = 0
    for right in range(len(s)):
        # Shrink window from left until no duplicate
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        # Add current character to set
        char_set.add(s[right])

        window_len = (right - left) + 1

        # Update maximum length
        max_len = max(max_len, window_len)
