class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        cur = []
        nums.sort()

        def helper(i: int, sum: int):
            if sum == target:
                res.append(cur.copy())
                return

            # At each level, try all possible choices
            for j in range(i, len(nums)):
                # pruning
                if sum + nums[j] > target:
                    return
                cur.append(nums[j])
                helper(j, sum + nums[j])
                cur.pop()

        helper(0, 0)
        return res