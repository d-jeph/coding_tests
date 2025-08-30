"""
You've begun your new job to organize newspapers. Each morning, you are to separate the
newspapers into smaller piles and assign each pile to a co-worker.
This way, your co-workers can read through the newspapers and examine their contents simultaneously.

Each newspaper is marked with a read time to finish all its contents. A worker can read one newspaper at a time,
and, when they finish one, they can start reading the next. Your goal is to minimize the
amount of time needed for your co-workers to finish all newspapers.

Additionally, the newspapers came in a particular order, and you must not disarrange the original
ordering when distributing the newspapers. In other words, you cannot pick and choose newspapers
randomly from the whole pile to assign to a co-worker, but rather you must take a subsection of
consecutive newspapers from the whole pile.

What is the minimum amount of time it would take to have your coworkers go through all the newspapers?
That is, if you optimize the distribution of newspapers, what is the longest reading time among all piles?

Example 1:
Input: newspapers_read_times = [7,2,5,10,8], num_coworkers = 2
Output: 18
Explanation:
Assign first 3 newspapers to one coworker then assign the rest to another.
The time it takes for the first 3 newspapers is 7 + 2 + 5 = 14 and for the last 2 is 10 + 8 = 18.
"""


def feasible(newspapers_read_times: list[int], num_coworkers: int, limit: int) -> bool:
    # time to keep track of the current worker's time spent, num_workers to keep track of the number of coworkers used
    time, num_workers = 0, 0
    for read_time in newspapers_read_times:
        # check if current time exceeds the given time limit
        if time + read_time > limit:
            time = 0
            num_workers += 1
        time += read_time
    # edge case to check if we needed an extra worker at the end
    if time != 0:
        num_workers += 1
    # check if the number of workers we need is more than what we have
    return num_workers <= num_coworkers


def newspapers_split(newspapers_read_times: list[int], num_coworkers: int) -> int:
    low, high = max(newspapers_read_times), sum(newspapers_read_times)
    ans = -1
    while low <= high:
        mid = (low + high) // 2
        # helper function to check if a time works
        if feasible(newspapers_read_times, num_coworkers, mid):
            ans = mid
            high = mid - 1
        else:
            low = mid + 1
    return ans
