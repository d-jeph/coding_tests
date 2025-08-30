"""
Given an array of integers and an integer target, find a subarray that sums to target and
return the start and end indices of the subarray.
Input: arr: 1 -20 -3 30 5 4 target: 7

Output: 1 4

Explanation: -20 - 3 + 30 = 7. The indices for subarray [-20,-3,30] is 1 and 4 (right exclusive).

Time Complexity: O(n)

Space Complexity: O(n)

NB: sum of a subarray [i, j] is equal to the sum of [0, j] minus the sum of [0, i - 1].

We keep a dictionary of prefix_sum: index while going through the array calculating prefix_sum.
If at any point, prefix_sum - target is in the dictionary, we have found our subarray.
"""


def subarray_sum(arr: list[int], target: int) -> list[int]:
    # prefix_sum 0 happens when we have an empty array
    prefix_sums = {0: 0}
    cur_sum = 0
    print(arr)
    for i in range(len(arr)):
        cur_sum += arr[i]

        complement = cur_sum - target
        print(
            f"i  = {arr[i]}, prefix_sums={prefix_sums}, cur_sum = {cur_sum}, complement={complement}"
        )
        if complement in prefix_sums:
            return [prefix_sums[complement], i + 1]
        prefix_sums[cur_sum] = i + 1
    return []


print(subarray_sum([1, 3, -3, 8, 5, 7], 5))


"""
Find the total number of subarrays that sums up to target.
"""

from collections import Counter


def subarray_sum_total(arr: list[int], target: int) -> int:
    prefix_sums: Counter[int] = Counter()
    prefix_sums[0] = 1  # since empty array's sum is 0
    cur_sum = 0
    count = 0
    for val in arr:
        cur_sum += val
        complement = cur_sum - target
        if complement in prefix_sums:
            count += prefix_sums[complement]
        prefix_sums[cur_sum] += 1
    return count


"""
Given an integer array nums, calculate the sum of elements between indices left and right (inclusive). 
You need to answer multiple queries efficiently. 
You are required to preprocess the array so that each query can be answered in constant time.

Example: Input: nums = [1, 2, 3, 4], sumRange(1, 3). Output: 9.
"""
from itertools import accumulate


def init_sum_array(nums: list[int]) -> list[int]:
    return list(accumulate(nums, initial=0))


def range_sum_query_immutable(nums: list[int], left: int, right: int) -> int:
    cumulative_sum = init_sum_array(nums)
    return cumulative_sum[right + 1] - cumulative_sum[left]


def product_of_array_except_self(nums: list[int]) -> list[int]:
    length = len(nums)
    result = [1] * length

    left = 1
    for i in range(length):
        result[i] = left
        left *= nums[i]

    right = 1
    for i in reversed(range(length)):
        result[i] *= right
        right *= nums[i]

    return result


def product_of_array_except_self_2(self, nums: List[int]) -> List[int]:
    prod, zero_cnt = 1, 0
    for num in nums:
        if num:
            prod *= num
        else:
            zero_cnt += 1
    if zero_cnt > 1:
        return [0] * len(nums)

    res = [0] * len(nums)
    for i, c in enumerate(nums):
        if zero_cnt:
            res[i] = 0 if c else prod
        else:
            res[i] = prod // c
    return res


def product_of_array_except_self_3(self, nums: List[int]) -> List[int]:
    n = len(nums)
    res = [0] * n
    pref = [0] * n
    suff = [0] * n

    pref[0] = suff[n - 1] = 1
    for i in range(1, n):
        pref[i] = nums[i - 1] * pref[i - 1]
    for i in range(n - 2, -1, -1):
        suff[i] = nums[i + 1] * suff[i + 1]
    for i in range(n):
        res[i] = pref[i] * suff[i]
    return res
