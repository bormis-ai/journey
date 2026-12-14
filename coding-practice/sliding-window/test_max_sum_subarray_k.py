# Max Sum of Subarrays of Size K (cold re-solve, Sun Dec 13).
# Return the largest sum of any k consecutive numbers; raise
# ValueError if the list is shorter than k.
# Pattern: fixed-size sliding window (add the new, drop the old).
# Time O(n). Space O(1) extra (nums[:k] briefly copies k items).


def max_sum(nums: list[int], k: int) -> int:
    if len(nums) < k:
        raise ValueError("Length of list is less than k.")

    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum


assert max_sum([2, 1, 5, 1, 3, 2], 3) == 9
assert max_sum([4, 2, 1], 3) == 7
assert max_sum([3, 8, 2], 1) == 8
assert max_sum([-3, -1, -2], 2) == -3

try:
    max_sum([], 3)
except ValueError:
    pass
else:
    raise AssertionError("expected ValueError")
