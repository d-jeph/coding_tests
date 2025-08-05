"""
1. An array with an odd number of elements is said to be centered if all elements (except the middle one) are strictly greater than the value of the middle element.
Note that only arrays with an odd number of elements have a middle element.
Write a function that accepts an integer array and returns 1 if it is a centered array, otherwise it returns 0.
"""


def is_centered_array(arr):
    if len(arr) % 2 == 0:
        return 0
    mid = len(arr) // 2
    for i in range(len(arr)):
        if i != mid and arr[i] <= arr[mid]:
            return 0
    return 1


# Example usage:
print(is_centered_array([3, 2, 1, 4, 1]))  # 1


"""
2. Write a function that takes an array of integers as an argument and 
returns a value based on the sums of the even and odd numbers in the array. 
Let X = the sum of the odd numbers in the array and let Y = the sum of the even numbers. 
The function should return X – Y
"""


def sum_odd_even_difference(arr):
    odd_sum = sum(x for x in arr if x % 2 != 0)
    even_sum = sum(x for x in arr if x % 2 == 0)
    return odd_sum - even_sum


# Example usage:
print(sum_odd_even_difference([3, 3, 4, 4]))  # 3


"""
3. Write a function that accepts a character array, a zero-based start position and a length. 
It should return a character array containing containing length characters starting with the startcharacter of the input array. 
The function should do error checking on the start position and the length and return null if the either value is not legal.
"""


def extract_characters(arr, start, length):
    if start < 0 or length < 0 or start + length > len(arr):
        return None
    return arr[start : start + length]


# Example usage:
print(extract_characters(["a", "b", "c", "d", "e"], 1, 3))  # ['b', 'c', 'd']
print(extract_characters(["a", "b", "c", "d", "e"], 0, 2))  # ['a', 'b']
print(extract_characters(["a", "b", "c", "d", "e"], 2, 5))  # None


"""
4. Write a function to reverse an integer using numeric operators and 
without using any arrays or other data structures.
"""


def reverse_integer(n):
    reversed_num = 0
    is_negative = n < 0
    n = abs(n)

    while n > 0:
        digit = n % 10
        reversed_num = reversed_num * 10 + digit
        n //= 10

    return -reversed_num if is_negative else reversed_num


# Example usage:
print(reverse_integer(123))  # 321
print(reverse_integer(-12345))  # -54321
print(reverse_integer(1000))  # 1


"""
5. Write a function to return an array containing all elements common to two given arrays 
containing distinct positive integers. You should not use any inbuilt methods. 
You are allowed to use any number of arrays.
"""


def common_elements(arr1, arr2):
    common = []
    for elem in arr1:
        if elem in arr2 and elem not in common:
            common.append(elem)
    return common


# Example usage:
print(common_elements([1, 8, 3, 2], [4, 2, 6, 1]))  # [3, 4]
print(common_elements([1, 8, 3, 2, 6], [2, 6, 1]))  # []
print(common_elements([1, 2, 3], [1, 2, 3]))  # [1, 2, 3]


"""
6. Consider an array A with n of positive integers. 
An integer idx is called a POE (point of equilibrium) of A, if A[0] + A[1] + … + A[idx - 1] is equal to A[idx + 1] + A[idx + 2] + … + A[n - 1]. 
Write a function to return POE of an array, if it exists and -1 otherwise. 
"""


def find_poe(arr):
    total_sum = sum(arr)
    left_sum = 0

    for i in range(len(arr)):
        right_sum = total_sum - left_sum - arr[i]
        if left_sum == right_sum:
            return i
        left_sum += arr[i]

    return -1


# Example usage:
print(find_poe([1, 2, 3, 4, 6]))  # 3
print(find_poe([1, 2, 3, 4, 5]))  # -1
print(find_poe([2, 3, 1, 4, 5]))  # 2


"""
7. Write a function nextPerfectSquare that returns the first perfect square that is greater than
it's integer argument. A perfect square is an integer that is equal to some integer squared.

For example 16 is a perfect square because 16 = 4*4. However 15 is not a perfect square because
there is no integer n such that 15 = n*n.

"""


def next_perfect_square(n):
    if n < 0:
        return 0
    next_square = int(n**0.5) + 1
    return next_square * next_square


"""
8. An array is called zero-balanced if its elements sum to 0 and for each positive element n,
there exists another element that is the negative of n. Write a function named isZeroBalanced
that returns 1 if its argument is a zero-balanced array. Otherwise it returns 0.
"""


def isZeroBalanced(arr):
    if sum(arr) != 0:
        return 0
    for n in arr:
        if n > 0 and -n not in arr:
            return 0
    return 1


"""
9. A wave array is defined to an array which does not contain two even numbers or two odd
numbers in adjacent locations. So {7, 2, 9, 10, 5}, {4, 11, 12, 1, 6}, {1, 0, 5} and {2} are all wave
arrays. But {2, 6, 3, 4} is not a wave array because the even numbers 2 and 6 are adjacent to
each other.
Write a function named isWave that returns 1 if its array argument is a Wave array, otherwise it
returns 0.
"""


def isWave(arr):
    for i in range(len(arr) - 1):
        if arr[i] % 2 == arr[i + 1] % 2:
            return 0
    return 1


"""
10.  A twin prime is a prime number that differs from another prime number by 2. Write a function
named isTwinPrime with an integer parameter that returns 1 if the parameter is a twin prime,
otherwise it returns 0. Recall that a prime number is a number with no factors other than 1 and
itself.
"""


def isTwinPrime(n):
    if n < 2:
        return 0
    if n % 2 == 0:
        return 0
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return 0
    return 1 if isTwinPrime(n - 2) else 0


"""
11 Define a Triple array to be an array where every value occurs exactly three times.
For example, {3, 1, 2, 1, 3, 1, 3, 2, 2} is a Triple array.
The following arrays are not Triple arrays
{2, 5, 2, 5, 5, 2, 5} (5 occurs four times instead of three times)
{3, 1, 1, 1} (3 occurs once instead of three times)
Write a function named isTriple that returns 1 if its array argument is a Triple array. Otherwise it
returns 0.
"""


def isTriple(arr):
    counts = {}
    for n in arr:
        counts[n] = counts.get(n, 0) + 1
    for count in counts.values():
        if count != 3:
            return 0
    return 1


"""
12. Define the n-upcount of an array to be the number of times the partial sum goes from less than
or equal to n to greater than n during the calculation of the sum of elements of the array.
if you are programming in Java or C#, the function signature is int nUpCount(int[] a, int n)
"""


def n_up_count(arr, n):
    count = 0
    partial_sum = 0
    for num in arr:
        partial_sum += num
        if partial_sum > n:
            count += 1
    return count


"""
13. Write a function named primeCount with signature int primeCount(int start, int end);
The function returns the number of primes between start and end inclusive.
Recall that a prime is a positive integer greater than 1 whose only integer factors are 1 and itself.
"""


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


def prime_count(start, end):
    count = 0
    for num in range(start, end + 1):
        if is_prime(num):
            count += 1
    return count


"""
14. A fancy number is a number in the sequence 1,1,5,17,61,... Note the first two fancy numbers
are 1 and any fancy number other than the first two is sum of three times previous one and two times
the one before that. see below
1,
1,
3*1 + 2*1 = 5,  
5*3 + 2*1 = 17,
17*3 + 5*2 = 61
Write a function named isFancy that returns 1, if it's integer argument is a Fancy number,
otherwise it returns 0.
"""


def is_fancy(n):
    if n < 1:
        return 0
    if n == 1:
        return 1
    fancy_numbers = [1, 1]
    while fancy_numbers[-1] < n:
        next_fancy = 3 * fancy_numbers[-1] + 2 * fancy_numbers[-2]
        fancy_numbers.append(next_fancy)
    return 1 if n in fancy_numbers else 0


"""
15. A Meera array is any array that contains the value 1 if and only if it contains 9.
The array {7,9,0,10,1} is a Meera array because it contains 1 and 9.
The array {6,10,8} is a Meera array because it contains no 1 and no 9.
The array {7,6,1} is not a Meera array because it contains 1 but does not contain a 9.
The array {9,10,0} is not a Meera array because it contains a 9 but does not contain 1.
It is okay if a Meera array contains more than one value 1 and more than one 9.
So the array {1,1,0,8,0,9,9,1} is a Meera array.
Write a function named isMeera that returns 1 if it's array argument is a Merra array
and returns 0 otherwise.
"""


def isMeera(arr):
    has1 = 1 in arr  # Check if array contains 1
    has9 = 9 in arr  # Check if array contains 9

    # Meera array: contains 1 if and only if it contains 9
    # This means: (has1 AND has9) OR (NOT has1 AND NOT has9)
    return (has1 and has9) or (not has1 and not has9)


"""
16. A Bean array is defined to be an integer array where for every value n in the array,
there is also an element 2n, 2n+1 or n/2 in the array.

for example {4,9,8} is a Bean array because for 4,8 is present, for 9, 4 is present, for 8, 4 is present.
Other Bean arrays include {2,2,5,11,23}, {7,7,3,6} and {0}
The array {3,8,4} is not a Bean array because of the value 3 which requires that the array contains
either the value 6, 7 or 1 and none of these values are in the array.
Write a function named isBean that returns 1 if it's array argument is a Bean array,
otherwise it returns a 0.
if you are programming in Java or C#, the function signature is int isBean(int[] a)
"""


def isBean(arr):
    for n in arr:
        if not (2 * n in arr or 2 * n + 1 in arr or (n % 2 == 0 and n // 2 in arr)):
            return 0
    return 1


"""
17. Consider the positive integer 50. Note that 50 = 25 + 25 = 5^2 + 5^2 and 50 = 1 + 49 = 1^2 + 7^2,
Thus 50 can be expressed as a sum of the two squares in two different ways.
Write a method whether or not a positive integer n can be expressed as a sum of two squares in
exactly two different ways. The signature of the function is answerOne(n)
"""


def answerOne(n):
    count = 0
    for i in range(int(n**0.5) + 1):
        for j in range(i, int(n**0.5) + 1):
            if i**2 + j**2 == n:
                count += 1
                if count > 2:
                    return 0
    return 1 if count == 2 else 0


"""
18. Write a function that will return the most occurring number in an array. If there is more than
one such number, the function may return any one of them.
the function signature is answerTwo(arr)
"""


def answerTwo(arr):
    counts = {}
    for n in arr:
        counts[n] = counts.get(n, 0) + 1
    max_count = max(counts.values())
    for n, count in counts.items():
        if count == max_count:
            return n


"""
19. Write a function that will return 1 if an integer array satisfies the following conditions and returns 0 otherwise.
1. it has even numbers of elements
2. Sum of all the numbers in the first half of the array is equal to the sum of all the numbers in the second half of the array.
"""


def isBalancedArray(arr):
    if len(arr) % 2 != 0:
        return 0
    mid = len(arr) // 2
    sum_first_half = sum(arr[:mid])
    sum_second_half = sum(arr[mid:])
    return 1 if sum_first_half == sum_second_half else 0


"""
20. A Madhav array has the following property.
a[0] = a[1] + a[2] = a[3] + a[4] + a[5] = a[6] + a[7] + a[8] + a[9] = ...
The length of a Madhav array must be n*(n+1)/2 for some n.
Write a method named isMadhavArray that returns 1 if its array argument is a Madhav array,
otherwise it returns 0
"""


def isMadhavArray(arr):
    n = 0
    length = len(arr)
    while n * (n + 1) // 2 < length:
        n += 1
    if n * (n + 1) // 2 != length:
        return 0
    current_index = 0
    for i in range(n):
        segment_sum = sum(arr[current_index : current_index + i + 1])
        if i == 0:
            first_value = segment_sum
        elif segment_sum != first_value:
            return 0
        current_index += i + 1
    return 1


"""
21. An array is defined to be inertial if the following conditions hold:
a. it contains at least one odd value
b. the maximum value in the array is even
c. every odd value is greater than every even value that is not the maximum value.
so {11,4,20,9,2,8} is inertial because
 - it contains at least one odd value
 - the maximum value in the array is 20 which is even
 - the two odd values (11 and 9) are greater than all the even values that are not
equal to 20 (the maximum), i.e {4,2,8}.
However, {12,11,4,9,2,3,10} is not inertial because it fails condition (c), i.e.
10 (which is even) is greater than 9 (which is odd), and 10 is not the maximum value
in the array.

Write a function called isInertial that accepts an integer array and returns 1 if the array
is inertial; otherwise it returns 0.
"""


def isInertial(arr):
    has_odd = False
    max_value = float("-inf")
    even_values = []
    for n in arr:
        if n % 2 == 1:
            has_odd = True
        if n > max_value:
            max_value = n
    if not has_odd or max_value % 2 == 1:
        return 0
    for n in arr:
        if n % 2 == 1 and n <= max_value:
            continue
        if n % 2 == 0 and n != max_value and n >= 0:
            even_values.append(n)
    for odd in arr:
        if odd % 2 == 1:
            for even in even_values:
                if odd <= even:
                    return 0
    return 1


"""
22. Define a square pair to be the tuple <x,y> where x and y are positive, non-zero integers,
x<y and x+y is a perfect square. A perfect square is an integer whose square root is also
an integer, e.g 4,9,16 are perfect squares but 3,10,and 17 are not.

Write a function named countSquarePairs that takes an array and returns the number of square
pairs that can be constructed from the elements in the array.
For example, if  the array is {11,5,4,20} the function would return 3 because the only square
pairs that can be constructed from those numbers are <5,11>,<5,20> and <4,5>.
You may assume that there exists a function named isPerfectSquare that returns 1 if
its argument is a perfect square and 0 otherwise. isPerfectSquare(4) returns 1 and
isPerfectSquare(8) returns 0.
"""


def isPerfectSquare(n):
    if n < 0:
        return 0
    root = int(n**0.5)
    return 1 if root * root == n else 0


def countSquarePairs(arr):
    count = 0
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            x, y = arr[i], arr[j]
            if x < y and isPerfectSquare(x + y):
                count += 1
    return count


"""
Consider the following algorithm
- Start with a positive number n
- if n is even then divide by 2
- if n is odd then multiply by 3 and add 1
-* continue this until n becomes 1

The Guthrie sequence of a positive number n is defined to be the numbers generated by the above algorithm.

For example, the Guthrie sequence of the number 7 is
7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1
It is easy to see that this sequence was generated from number 7 by the above algorithm.
Since 7 is odd, multiply by 3 and add 1 to get 22 which is the second number of the sequence.
Since 22 is even, divide by 2 to get 11 which is the third number of the sequence.
11 is odd, multiply by 3 and add 1 to get 34 which is the fourth number of the sequence and so on.

Note: the first number of a Guthrie sequence is always the number that generated the sequence and
the last number is always 1.

Write a function named isGuthrieSequence which returns 1 if the elements of the array form a
Guthrie sequence. Otherwise, it returns 0.
"""


def isGuthrieSequence(arr):
    if not arr or arr[-1] != 1:
        return 0

    n = arr[0]
    for i in range(1, len(arr)):
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1

        if n != arr[i]:
            return 0

    return 1


"""
The Stanton measure of an array is computed as follows. Count the number of 1s in the array.
Let this count be n. The Stanton measure is the number of times that n appears in the array.
For example, the Stanton measure of {1,4,3,2,1,2,3,2} is 3 because 1 occurs 2 times in the array and
2 occurs 3 times.
Write a function named stantonMeasure that returns the Stanton measure of its array argument.
"""


def stantonMeasure(arr):
    n = arr.count(1)
    return arr.count(n)


"""
The sum factor of an array is defined to be the number of times that the sum of the array appears
as an element of the array. So the sum factor of {1,-1,1,-1,1,-1,1} is 4 because the sum of the elements
of the array is 1 and 1 appears four times in the array.
And the sum factor of {1,2,3,4} is 0 because the sum of the elements of the array is 10 and 10
does not occur as an element of the array. The sum factor of the empty array is defined to be 0.
"""


def sumFactor(arr):
    if not arr:
        return 0

    total = sum(arr)
    return arr.count(total)


"""
An integer array is said to be evenSpaced, if the difference between the largest value
and the smallest value is an even number.

Write a function isEvenSpaced(int[] a) that will return 1 if it is evenSpaced and 0 otherwise.
"""


def isEvenSpaced(a):
    if not a:
        return 0

    max_val = max(a)
    min_val = min(a)
    return 1 if (max_val - min_val) % 2 == 0 else 0


"""
A Sub Array is defined to be an array in which each element is greater than sum of all
elements after that. see example below:
{13,6,3,2} is a sub array. Note that 13 > 6+3+2, 6 > 3+2, 3>2.
{11,5,3,2} is NOT a sub array. Note that 5 is not greater than 3+2.
Write a function named isSub that returns 1 if its array argument is a Sub array. otherwise it returns 0.
"""


def isSub(arr):
    n = len(arr)
    for i in range(n):
        if arr[i] <= sum(arr[i + 1 :]):
            return 0
    return 1


"""
An isSym (even/odd Symmetric) array is defined to be an array in which even numbers
and odd numbers appear in the same order from "both directions".
You can assume array has at least one element.
{2,7,9,10,11,5,8} is a isSym array.
Note that from left to right or right to left we have even,odd,odd,even,odd,odd,even.

{9,8,7,13,14,17} is a isSym array.
Note from left to right or right to left we have {odd,even,odd,odd,even,odd}

However, {2,7,8,9,11,13,10} is NOT a isSym array.
From left to right we have {even,odd,even,odd,odd,odd,even}
From right to left we have {even,odd,odd,odd,even,odd,even} which is not the same.

Write a function named isSym that returns 1 if its array argument is a isSym array,
otherwise it returns 0.
"""


def isSym(arr):
    n = len(arr)
    for i in range(n // 2):
        if (arr[i] % 2) != (arr[n - 1 - i] % 2):
            return 0
    return 1 if n % 2 == 0 or arr[n // 2] % 2 == arr[n // 2 - 1] % 2 else 0
