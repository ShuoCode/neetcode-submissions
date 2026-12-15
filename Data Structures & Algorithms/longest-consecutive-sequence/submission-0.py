class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1
        if len(nums) == 0:
            return 0

        res = 1
        currLen = 1
        nums.sort()

        for i in range(1, len(nums)):
            if nums[i] == nums[i-1] + 1:
                currLen += 1
            elif nums[i] != nums[i-1]:
                res = max(res, currLen)
                currLen = 1
        
        return max(res, currLen)