import bisect

class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        # sort jobs by start time, end time, profit
        jobs = sorted(zip(startTime, endTime, profit))

        # min heap that stores end time and max profit until that end time
        min_heap = []
        best = 0

        for start, end, p in jobs:
            # look for max profit before curr job start
            while min_heap and min_heap[0][0] <= start:
                best = max(best, heapq.heappop(min_heap)[1])
            heapq.heappush(min_heap, (end, p + best))

        # Check schedules still in heap 
        while min_heap:
            best = max(best, heapq.heappop(min_heap)[1])

        return best

        # 4   6   7   10  11
        # 2   3   5   7   4
        # 100 100 150 140 180
        

        # sort jobs by end time, start time, profit
        # jobs = sorted(zip(endTime, startTime, profit))
        # ends = [job[0] for job in jobs]
        # dp = [0] * (len(jobs)+1)

        # for i, (end, start, p) in enumerate(jobs):
            # Find the rightmost job that ends before the current job's start
            # idx = bisect.bisect_right(ends, start) - 1
            # Either take this job or skip the job
            # take = p + (dp[idx+1] if idx >= 0 else 0)
            # skip = dp[i]
            # dp[i+1] = max(take, skip)

        # return dp[-1]


