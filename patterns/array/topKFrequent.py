"""
Given an integer array nums and an integer k, return the k most frequent elements.
You may return the answer in any order.
Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]

"""


def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    """
    Time Complexity: m*nlogn
    """
    dic = {}

    for v in nums:
        dic[v] = 1 + dic.get(v, 0)

    dic_sorted = sorted(dic.items(), key=lambda kv: kv[1], reverse=True)

    return [t[0] for t in dic_sorted[:k]]


def topKFrequent2(self, nums: List[int], k: int) -> List[int]:
    """
    Time Complexity: (n)
    """
    counter = {}
    freq_list = [[] for _ in range(len(nums) + 1)]

    for i in nums:
        counter[i] = counter.get(i, 0) + 1

    result = []
    for num, freq in counter.items():
        freq_list[freq].append(num)

    for i in range(len(freq_list) - 1, -1, -1):
        for num in freq_list[i]:
            result.append(num)
            if len(result) == k:
                return result
