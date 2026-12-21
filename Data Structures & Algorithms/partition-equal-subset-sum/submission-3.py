class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False

        target = sum(nums) // 2
        dp = [False] * (target + 1)
        nextDp = [False] * (target + 1)

        dp[0] = True
        nextDp[0] = True

        # initialize case nums[0]
        for t in range(1, target + 1):
            if t == nums[0]:
                dp[t] = True

        for i in range(1, len(nums)):
            for t in range(1, target + 1):
                # not include nums[i]
                noIncludeCurrNum = dp[t]
                # include nums[i]
                # check whether nums[i] can be included
                if t < nums[i]:
                    includeCurrNum = False
                else:
                    includeCurrNum = dp[t - nums[i]]

                nextDp[t] = includeCurrNum or noIncludeCurrNum

            dp, nextDp = nextDp, dp

        return dp[target]