class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        res = cur = 0

        for num in nums:
            if num - 1 not in numset:
                cur += 1
                while num + 1 in numset:
                    cur += 1
                    num += 1
                res = max(cur, res)
                cur = 0
        return res