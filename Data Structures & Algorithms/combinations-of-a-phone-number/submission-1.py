class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        d2c = {"2":"abc", "3":"def", "4":"ghi","5":"jkl", "6":"mno", \
                "7":"pqrs", "8":"tuv", "9":"wxyz"}
                
        if not digits:
            return []

        res = []

        def backtrack(i: int, cur: str):
            if i == len(digits):
                res.append(cur)
                return

            for c in d2c[digits[i]]:
                # cur does not change after calling backtrack(cur + c)
                # so it is clean to use for next iteration
                # but if cur is list, and cur.append is needed
                # then cur.pop must needed before getting into next iteration turn
                # because once cur.append is called, cur changed for next for iteration
                backtrack(i + 1, cur + c)

        backtrack(0, "")
        return res 