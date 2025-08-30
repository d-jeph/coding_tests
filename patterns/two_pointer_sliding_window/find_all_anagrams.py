"""
Given a string original and a string check, find the starting index of all substrings of original that is an anagram of check. The output must be sorted in ascending order.

Parameters
original: A string
check: A string
Result
A list of integers representing the starting indices of all anagrams of check.
Examples
Example 1
Input: original = "cbaebabacd", check = "abc"

Output: [0, 6]

Explanation: The substring from 0 to 2, "cba", is an anagram of "abc", and so is the substring from 6 to 8, "bac"
"""

from collections import Counter


def find_all_anagrams(original: str, check: str) -> list[int]:
    """
    Time Complexity: O(n) where n is the size of original

    Space Complexity: O(1) where 1 is the size of check
    """
    index_list = []
    len_check = len(check)
    check_map = Counter(check)
    for i in range(0, len(original)):
        window_map = Counter(original[i : (i + len_check)])
        if check_map == window_map:
            index_list.append(i)

    return index_list
