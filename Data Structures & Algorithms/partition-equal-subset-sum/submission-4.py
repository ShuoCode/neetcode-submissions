class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False

        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for n in nums:
            for t in list(dp):
                if t + n == target:
                    return True
                if t + n < target:
                    dp.add(t + n)

        return False