"""
Given input nums = [1, 6, 3, 1, 2, 4, 5] and target = 10, then the longest subarray
that does not exceed 10 is [3, 1, 2, 4], so the output is 4 (length of [3, 1, 2, 4]).
"""


def subarray_sum_longest(nums: list[int], target: int) -> int:
    max_length = 0
    left = 0
    current_sum = 0

    for right in range(len(nums)):
        current_sum += nums[right]  # Include current element

        # Shrink window until sum is valid
        while current_sum > target:
            current_sum -= nums[left]
            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length
