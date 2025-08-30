"""
Koko loves to eat bananas. There are n piles of bananas, the ith pile has piles[i] bananas.
The guards have gone and will come back in h hours.

Koko can decide her bananas-per-hour eating speed of k. Each hour, she chooses some pile of bananas and eats k bananas from that pile.
If the pile has less than k bananas, she eats all of them instead and will not eat any more bananas during this hour.

Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.

Return the minimum integer k such that she can eat all the bananas within h hours.

"""

import math
from typing import List


def minEatingSpeed(self, piles: List[int], h: int) -> int:
    left, right = 1, max(piles)

    result = right

    while left <= right:
        total_hours = 0

        mid_k = (left + right) // 2

        for pile in piles:
            hours_to_eat_pile = math.ceil(pile / mid_k)
            total_hours += hours_to_eat_pile

        if total_hours <= h:
            result = min(mid_k, result)
            right = mid_k - 1
        else:
            left = mid_k + 1

    return result
