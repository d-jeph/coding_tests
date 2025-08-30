from typing import List

"""
Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.

Time Complexity: O(n)
Space Complexity: O(1)
"""

def trap(self, height: List[int]) -> int:
    if len(height) < 3:
        return 0

    left = 0
    right = len(height) - 1

    left_max = 0
    right_max = 0
    water_trapped = 0

    while left < right:
        if height[left] < height[right]:
            # process the left side
            if height[left] >= left_max:
                left_max = height[left]
            else:
                # water can be trapped here
                water_trapped += left_max - height[left]
            left += 1

        else:
            # process the right side
            if height[right] >= right_max:
                right_max = height[right]
            else:
                # water can be trapped here
                water_trapped += right_max - height[right]

            right -= 1

    return water_trapped


def trap_brute_force(height):
    """
    Alternative brute force solution for comparison.
    Time Complexity: O(n²), Space Complexity: O(1)
    """
    if not height:
        return 0

    water_trapped = 0
    n = len(height)

    for i in range(1, n - 1):  # Skip first and last bars
        # Find max height to the left
        left_max = max(height[: i + 1])
        # Find max height to the right
        right_max = max(height[i:])
        # Water level at position i
        water_level = min(left_max, right_max)
        # Add trapped water (if any)
        if water_level > height[i]:
            water_trapped += water_level - height[i]

    return water_trapped
