class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        R = len(obstacleGrid)
        C = len(obstacleGrid[0])

        if obstacleGrid[0][0] == 1 or obstacleGrid[R - 1][C - 1] == 1:
            return 0

        dp = [0] * (C + 1)
        dp[C - 1] = 1

        for row in range(R - 1, -1, -1):
            for col in range(C - 1, -1, -1):
                if obstacleGrid[row][col]:
                    dp[col] = 0
                else:
                    dp[col] = dp[col] + dp[col + 1]
        
        return dp[0]