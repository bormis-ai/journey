# Can Attend Meetings: return True if no two meetings overlap.
# Meetings that only touch, like (0, 5) and (5, 10), don't conflict.
# Pattern: intervals (sort by start, compare each start with the
# previous end). Time O(n log n) for the sort, space O(n).

from typing import List


class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        meetings = sorted(intervals)
        for i in range(1, len(meetings)):
            if meetings[i][0] < meetings[i - 1][1]:
                return False
        return True
