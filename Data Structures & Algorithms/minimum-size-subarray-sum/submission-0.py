class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L = 0
        sum = 0
        length = float('inf')

        for R in range(len(nums)):
            sum += nums[R]
            while sum >= target:
                length = min(length, R - L + 1)
                sum -= nums[L]
                L += 1
        
        return 0 if length == float('inf') else length