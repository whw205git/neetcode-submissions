class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        min_heap = [(grid[0][0], 0, 0)] # max elevation, i, j
        visited = [[False] * n for _ in range(n)]
        visited[0][0] = True

        while min_heap:
            time, i, j = heapq.heappop(min_heap)
            if i == n-1 and j == n-1:
                return time

            for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
                nr, nc = i + dr, j + dc
                if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    heapq.heappush(min_heap, (max(grid[nr][nc], time), nr, nc))

        return -1