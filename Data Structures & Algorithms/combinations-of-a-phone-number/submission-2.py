class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        d2c = {"2":"abc", "3":"def", "4":"ghi","5":"jkl", "6":"mno", \
                "7":"pqrs", "8":"tuv", "9":"wxyz"}
        if not digits:
            return []

        res = []
        cur = []

        def backtrack(i: int, cur: List[str]):
            if i == len(digits):
                res.append("".join(cur))
                return

            for c in d2c[digits[i]]:
                cur.append(c)
                backtrack(i + 1, cur)
                cur.pop()

        backtrack(0, cur)
        return res