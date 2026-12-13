# Move Zeroes: move all zeros to the end, keeping the order of the
# non-zero numbers, in place.
# Pattern: two pointers (read/write). Time O(n), space O(1).

from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        if not nums:
            return
        write = 0
        for read, num in enumerate(nums):
            if num != 0:
                nums[read], nums[write] = nums[write], nums[read]
                write += 1
