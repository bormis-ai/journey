# Can Attend Meetings (cold re-solve, Wed Dec 16): return True if no two
# meetings overlap. Touching meetings, like [1, 5] and [5, 6], don't conflict.
# Pattern: intervals (sort by start, compare each start with the previous
# end). Time O(n log n) for the sort, space O(n) for the sorted copy.


def can_attend_meetings(meetings: list[list[int]]) -> bool:
    ordered_meetings = sorted(meetings)
    for i in range(1, len(ordered_meetings)):
        if ordered_meetings[i - 1][1] > ordered_meetings[i][0]:
            return False
    return True


def test_can_attend_meetings() -> None:
    meetings = [[0, 30], [5, 10], [15, 20]]
    assert not can_attend_meetings(meetings)

    meetings = [[7, 10], [2, 4]]
    assert can_attend_meetings(meetings)

    meetings = []
    assert can_attend_meetings(meetings)

    meetings = [[1, 5], [5, 6]]
    assert can_attend_meetings(meetings)


test_can_attend_meetings()
