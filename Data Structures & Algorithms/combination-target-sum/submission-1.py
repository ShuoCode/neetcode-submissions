class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def helper(i: int, sum: int, cur: List[int]):
            if sum == target:
                res.append(cur.copy())
                return
            if sum > target:
                return
            if i >= len(nums):
                return

            cur.append(nums[i])
            helper(i, sum + nums[i], cur)
            cur.pop()

            helper(i + 1, sum, cur)

        helper(0, 0, [])
        return res