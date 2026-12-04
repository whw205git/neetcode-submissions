class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        # Sort intervals by start value
        intervals.sort(key=lambda x:x[0])

        res = {}
        i = 0 # intervals index
        min_heap = [] # heap where key is size of interval and value is end of interval
        n = len(intervals)

        for q in sorted(queries):
            # insert intervals that start before q
            while i < n and intervals[i][0] <= q:
                heapq.heappush(min_heap, (intervals[i][1] - intervals[i][0] + 1, intervals[i][1]))
                i += 1

            # push out intervals that ended already
            while min_heap and min_heap[0][1] < q:
                heapq.heappop(min_heap)

            # top of heap is the smallest interval size for q
            res[q] = min_heap[0][0] if min_heap else -1

        return [res[q] for q in queries]
        