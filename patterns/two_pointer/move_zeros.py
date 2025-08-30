"""
Given an array of integers, move all the 0s to the back of the array while maintaining the relative order of the non-zero elements. Do this in-place using constant auxiliary space.

Input:

[1, 0, 2, 0, 0, 7]
Output:

[1, 2, 7, 0, 0, 0]


Time Complexity: O(n)\ Space Complexity: O(1)
"""


def move_zeros(nums: list[int]) -> None:
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1


"""
Alternative solution is to copy the non-zero elements to a new array, then copy the elements 
back to the original array and fill the rest with zeros
"""
