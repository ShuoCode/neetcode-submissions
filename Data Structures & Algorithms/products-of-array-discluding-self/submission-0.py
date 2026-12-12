class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pref = [0] * n
        suff = [0] * n
        res = [0] * n

        pref[0] = nums[0]
        suff[n - 1] = nums[n - 1]

        for i in range(1, n):
            pref[i] = nums[i] * pref[i - 1]
        for i in range(n - 2, -1, -1):
            suff[i] = nums[i] * suff[i + 1]

        res[0] = suff[1]
        res[n - 1] = pref[n - 2]

        for i in range(1, n - 1):
            res[i] = pref[i - 1] * suff[i + 1]

        return res