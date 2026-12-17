class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        cur = []

        def helper(i: int):
            if i >= len(nums):
                res.append(cur.copy())
                return
            
            cur.append(nums[i])
            helper(i + 1)
            cur.pop()

            helper(i + 1)
        
        helper(0)

        return res
            