class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROW = len(obstacleGrid)
        COL = len(obstacleGrid[0])
        if obstacleGrid[ROW - 1][COL - 1] == 1 or obstacleGrid[0][0] == 1:
            return 0
        
        path = [[0] * COL for i in range(ROW)]
        path[ROW - 1][COL - 1] = 1

        for c in range(COL - 2, -1, -1):
            if obstacleGrid[ROW - 1][c] == 1:
                path[ROW - 1][c] = 0
            else:
                path[ROW - 1][c] = path[ROW - 1][c + 1]

        for r in range(ROW - 2, -1, -1):
            if obstacleGrid[r][COL - 1] == 1:
                path[r][COL - 1] = 0
            else:
                path[r][COL - 1] = path[r + 1][COL - 1]

        for r in range(ROW - 2, -1, -1):
            for c in range(COL - 2, -1, -1):
                if obstacleGrid[r][c] == 1:
                    path[r][c] = 0
                else:
                    path[r][c] = path[r + 1][c] + path[r][c + 1]
        
        return path[0][0]