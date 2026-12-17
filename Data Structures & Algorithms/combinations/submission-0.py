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

            cur.append(i)
            helper(i + 1)

            cur.pop()
            helper(i + 1)

        helper(1)
        return res