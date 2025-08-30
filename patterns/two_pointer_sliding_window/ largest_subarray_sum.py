"""
Given an array (list) nums consisted of only non-negative integers,
find the largest sum among all subarrays of length k in nums.

For example, if the input is nums = [1, 2, 3, 7, 4, 1], k = 3, then the output
would be 14 as the largest length 3 subarray sum is given by [3, 7, 4] which sums to 14.
"""


def subarray_sum_fixed(nums: list[int], k: int) -> int:
    # WRITE YOUR BRILLIANT CODE HERE
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(k, len(nums)):
        # Remove leftmost element and add rightmost element
        window_sum = window_sum - nums[i - k] + nums[i]
        max_sum = max(max_sum, window_sum)

    return max_sum
