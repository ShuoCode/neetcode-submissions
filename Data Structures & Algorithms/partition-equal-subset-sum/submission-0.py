class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # Recursion
        # Can we find a subset whose sum equals sum(nums)/2

        total = sum(nums)
        if total % 2:
            return False
        
        target = total / 2

        def dfs(i: int, curSum: int):
            if curSum == target:
                return True
            if i == len(nums) or curSum > target:
                return False

            return dfs(i + 1, curSum) or dfs(i + 1, curSum + nums[i])


        return dfs(0, 0)