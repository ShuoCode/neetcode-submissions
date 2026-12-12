class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0
        R = len(heights) - 1
        maxAmnt= 0
        amnt = 0

        while L < R:
            amnt = (R - L) * min(heights[L], heights[R])
            maxAmnt = max(maxAmnt, amnt)

            if heights[L] < heights[R]:
                L += 1
            else:
                R -= 1
        
        return maxAmnt