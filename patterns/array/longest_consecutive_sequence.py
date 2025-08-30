"""
Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

You must write an algorithm that runs in O(n) time.
"""


def longestConsecutive(self, nums: List[int]) -> int:
    numsSet = set(nums)
    longest = 0
    for num in numsSet:
        if (num - 1) not in numsSet:
            seq_len = 1
            while (num + seq_len) in numsSet:
                seq_len += 1
            longest = max(longest, seq_len)

    return longest
