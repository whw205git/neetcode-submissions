class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        distances = []
        for i in range(n):
            for j in range(i+1, n):
                p1, p2 = points[i], points[j]
                manhattan_distance = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
                distances.append((manhattan_distance, i, j))
        distances.sort()

        # Need union find to find the minimum connected tree
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        min_cost, used = 0, 0
        for distance, i, j in distances:
            ri, rj = find(i), find(j)
            if ri != rj:
                parent[ri] = rj
                min_cost += distance
                used += 1
                if used == n-1:
                    break

        return min_cost
        