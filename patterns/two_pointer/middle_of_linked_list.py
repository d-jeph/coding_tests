"""
Find the middle node of a linked list.

Input: 0 1 2 3 4

Output: 2

Time Complexity: O(n)

Technically O(n/2), but since constants are omitted from the time complexity, we are left with just O(n).

Space Complexity: O(1)
"""

import math


class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def middle_of_linked_list(head: Node) -> int:
    # WRITE YOUR BRILLIANT CODE HERE
    s = f = head
    while f and f.next:
        f = f.next.next
        s = s.next

    return s.val


def build_list(nodes, f):
    val = next(nodes, None)
    if val is None:
        return None
    nxt = build_list(nodes, f)
    return Node(f(val), nxt)


if __name__ == "__main__":
    head = build_list(iter(input().split()), int)
    res = middle_of_linked_list(head)
    print(res)
