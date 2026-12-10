class Solution:
    def maxSum(self, nums: List[int], k: int) -> int:
        window_sum = sum(nums[:k])  # sum of the firstg window
        max_sum = window_sum

        for i in range(k,len(nums)):
            window_sum += nums[i] - nums[i - k]  # add new, drop old
            max_sum = max(max_sum, window_sum)
        
        return max_sum