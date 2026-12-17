class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        cur = []

        def helper(i: int):
            if len(cur) >= k:
                res.append(cur.copy())
                return
            if i > n:
                return

            optionStart = i
            optionEnd = n - (k - len(cur)) + 1
            for j in range(optionStart, optionEnd + 1):
                cur.append(j)
                helper(j + 1)
                cur.pop()
        
        helper(1)
        return res