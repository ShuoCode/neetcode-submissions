class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROW = len(obstacleGrid)
        COL = len(obstacleGrid[0])
        cache = {}

        def dfs(r, c):
            if c == COL or r == ROW or obstacleGrid[r][c] == 1:
                return 0
            if (r, c) in cache:
                return cache[(r, c)]
            if c == COL - 1 and r == ROW - 1:
                return 1
            
            cache[(r, c)] = dfs(r + 1, c) + dfs(r, c + 1)
            return cache[(r, c)]

        return dfs(0, 0)