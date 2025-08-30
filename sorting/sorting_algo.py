from typing import List
import sys

test_arr: List[int] = [5, 6, 2, 1, 3, 9]


def insertion_sort(elements):
    """
    The idea of an insertion sort is this: initially, only the first item is considered sorted.
    Then, for each item in the sequence, we "insert" that item into the sorted list
    by swapping it with the item before it until the item is smaller than the current item.

    For each n item in the list, the time complexity to insert it into the sorted list is O(i),
    where i is the index of that item. Overall, the time complexity is O(n * (n - 1) / 2),
    which is equivalent to O(n^2).
    """
    for i in range(len(elements)):
        current_item = i
        print(f"current_item={current_item}, i = {i}")
        while current_item > 0 and elements[current_item] < elements[current_item - 1]:
            # swap elements
            print(f"elements1={elements}")
            print(f"current_item1={current_item}")
            elements[current_item], elements[current_item - 1] = (
                elements[current_item - 1],
                elements[current_item],
            )
            print(f"elements2={elements}")
            print(f"current_item2={current_item}")
            current_item -= 1
            print(f"current_item3={current_item}")

    return elements


# print(insertion_sort(test_arr))


def bubble_sort(arr: List[int]) -> List[int]:
    """
    The idea of bubble sort is this: for each pass, we use a pointer to point at the first element of the list.
    For each cycle, we compare it to the next element in the list and swap them if the current item is greater,
    then move the pointer by one until it reaches the end of the list. We repeat this process until the list becomes sorted.
    The list is sorted if, during a pass, no swapping occurs.


    """

    while True:
        swapped: bool = False
        for i, n in enumerate(arr):
            print(i, n)
            if n < arr[i - 1] and i > 0:
                arr[i], arr[i - 1] = arr[i - 1], arr[i]
                swapped = True

        if swapped == False:
            break

    return arr


# print(bubble_sort(test_arr))


def selection_sort(arr: List[int]) -> List[int]:
    """
    The idea for this sorting algorithm is that during each cycle, we find the
    smallest item from the unsorted pile and add it to the sorted pile.

    To find the smallest element in the unsorted pile, we have a temporary variable
    keeping track of the index to the smallest element. We then compare each element in
    the unsorted pile to that element, updating the new index if necessary.

    After all the elements have been compared, we swap the element with the smallest
    index with the first element of the unsorted pile. The element is now part of the sorted pile.

    For each n item in the list, the time complexity to find the smallest item in the
    unsorted pile is O(n - i), where i is the index of that item. Overall, the time
    complexity is O(n * (n + 1) / 2), which is equivalent to O(n^2).
    """
    print(arr)
    for i in range(len(arr)):
        # Assume the current position as minimum
        min_index = i
        # Find the minimum element's index from the rest of the list
        for j in range(i, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        # Swap the minimum element with the first element
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# print(selection_sort(test_arr))


def binary_search(arr: list[int], target: int) -> int:
    # WRITE YOUR BRILLIANT CODE HERE
    arr_len = len(arr)
    left_pointer = 0
    right_pointer = arr_len - 1

    while left_pointer <= right_pointer:
        mid_index = (left_pointer + right_pointer) // 2
        if arr[mid_index] == target:
            return mid_index
        if arr[mid_index] < target:
            left_pointer = mid_index + 1
        else:
            right_pointer = mid_index - 1
    return -1


# print(binary_search([1, 2, 3, 5, 6, 9], 3))


def find_boundary(arr: list[bool]) -> int:
    """
    An array of boolean values is divided into two sections: The left section consists of all false, and the right section consists of all true. Find the First True in a Sorted Boolean Array of the right section, i.e., the index of the first true element. If there is no true element, return -1.

    Input: arr = [false, false, true, true, true]

    Output: 2

    Explanation: The first true's index is 2.

    Time Complexity: O(log(n))
    Space Complexity: O(1)
    """
    left, right = 0, len(arr) - 1
    boundary_index = -1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid]:
            boundary_index = mid
            right = mid - 1
        else:
            left = mid + 1

    return boundary_index


# print(find_boundary([False, False, False, False, True, True]))


def first_not_smaller(arr: list[int], target: int) -> int:
    # WRITE YOUR BRILLIANT CODE HERE
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        print(f"mid={mid}, left={left}")

        if arr[mid] < target:
            left = mid + 1
        elif arr[mid] > target:
            right = mid - 1
        else:
            return mid

    return 0


print(first_not_smaller([1, 2, 3, 5, 6, 9], 4))
