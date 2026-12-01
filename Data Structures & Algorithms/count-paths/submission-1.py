class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        num_paths = [[0] * n for _ in range(m)]

        for r in range(m):
            num_paths[r][0] = 1
        for c in range(n):
            num_paths[0][c] = 1
 
        for r in range(1, m):
            for c in range(1, n):
                num_paths[r][c] = num_paths[r-1][c] + num_paths[r][c-1]

        return num_paths[m-1][n-1]


        