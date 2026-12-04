class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m, n = len(matrix), len(matrix[0])

        dp = [[0] * n for _ in range(m)]

        def dfs(r: int, c: int) -> int:
            if dp[r][c] > 0:
                return dp[r][c]

            best = 1
            for dr, dc in [(0,1),(1,0),(-1,0),(0,-1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] > matrix[r][c]:
                    best = max(best, 1+dfs(nr, nc))
            dp[r][c] = best
            return best
            
        max_length = 0
        for i in range(m):
            for j in range(n):                
                max_length = max(max_length, dfs(i, j))

        return max_length 
