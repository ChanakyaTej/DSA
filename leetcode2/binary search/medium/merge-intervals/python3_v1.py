# Pushed: 2026-12-31 11:20:56 UTC
# Difficulty: Medium
# Runtime: 16 ms
# Memory: 22.7 MB

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        i=1
        intervals.sort()
        while i <len(intervals):
            if intervals[i-1][1]>=intervals[i][0]:
                intervals[i-1][1]=max(intervals[i][1],intervals[i-1][1])
                del intervals[i]
            else:
                i=i+1
        return intervals