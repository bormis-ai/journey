# Move Zeroes (cold re-solve, Thu Dec 10): move all zeros to the end,
# keeping the order of the non-zero numbers, in place.
# Pattern: two pointers (read/write). Time O(n), space O(1).


def move_zeroes(nums: list[int]) -> None:
    write = 0
    for read, val in enumerate(nums):
        if val != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1


def test_move_zeroes() -> None:
    nums = [0, 1, 0, 3, 12]
    move_zeroes(nums)
    assert nums == [1, 3, 12, 0, 0]

    nums = [0, 0, 0, 0, 0]
    move_zeroes(nums)
    assert nums == [0, 0, 0, 0, 0]

    nums = [0, 0, 0, 0, 1]
    move_zeroes(nums)
    assert nums == [1, 0, 0, 0, 0]

    nums = [1, 1, 3, 4, 5]
    move_zeroes(nums)
    assert nums == [1, 1, 3, 4, 5]

    nums = []
    move_zeroes(nums)
    assert nums == []


test_move_zeroes()
