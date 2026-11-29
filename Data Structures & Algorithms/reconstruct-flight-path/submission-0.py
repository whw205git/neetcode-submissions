class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        edges = {u: [] for u, _ in tickets}
        for src, dst in sorted(tickets, reverse=True):
            edges[src].append(dst)

        ans = []
        def walk(node):
            while edges.get(node):
                walk(edges[node].pop())
            ans.append(node)

        walk("JFK")
        return ans[::-1]
