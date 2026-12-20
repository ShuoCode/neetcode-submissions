class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # memoization
        total = sum(nums)
        if total % 2:
            return False
        
        target = total // 2

        cache = [[-1] * (target + 1) for i in range(len(nums))]

        def dfs(i: int, curSum: int):
            if curSum == target:
                return True 
            if i == len(nums) or curSum > target:
                return False
            if cache[i][curSum] != -1:
                return cache[i][curSum]

            cache[i][curSum] = dfs(i + 1, curSum) or dfs(i + 1, curSum + nums[i])

            return cache[i][curSum]

        return dfs(0, 0)