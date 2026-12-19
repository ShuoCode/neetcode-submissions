class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        perms = [[]]
        # nums = [1, 2]
        # perms = []
        # perms = [[1]]
        # perms = [[2, 1] [1, 2]]

        for n in nums:
            res = []
            for p in perms:
                for i in range(len(p) + 1):
                    pCopy = p.copy()
                    pCopy.insert(i, n)
                    res.append(pCopy)
            perms = res
        
        return res