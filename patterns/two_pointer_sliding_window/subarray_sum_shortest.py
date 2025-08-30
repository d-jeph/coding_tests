"""
This time given a positive integer array nums, we want to find the length of the
shortest subarray such that the subarray sum is at least target.
"""


def subarray_sum_shortest(nums: list[int], target: int) -> int:
    window_sum = 0
    length = len(nums) + 1
    left = 0
    for right in range(len(nums)):
        window_sum += nums[right]
        while window_sum >= target:
            length = min(length, right - left + 1)
            window_sum -= nums[left]
            left += 1
    if length > len(nums):
        return 0
    return length
