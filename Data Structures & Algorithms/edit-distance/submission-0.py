class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        distance = [[0]*(n+1) for _ in range(m+1)]

        for r in range(m+1):
            distance[r][0] = r
        for c in range(n+1):
            distance[0][c] = c

        for r in range(1, m+1):
            for c in range(1, n+1):
                if word1[r-1] == word2[c-1]:
                    # same chars
                    distance[r][c] = distance[r-1][c-1]
                else:
                    # different characters, take min of replace, delete, or insert
                    distance[r][c] = 1 + min(distance[r-1][c-1], distance[r-1][c], distance[r][c-1])

        return distance[m][n]

                    
        