class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        L = 0
        R = len(height) - 1
        lMax = height[L]
        rMax = height[R]

        while L <= R:
            lMax = max(lMax, height[L])
            rMax = max(rMax, height[R])
            if lMax <= rMax:
                res += lMax - height[L]
                L += 1
            else:
                res += rMax - height[R]
                R -= 1
        
        return res