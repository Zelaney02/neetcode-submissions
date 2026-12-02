class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        count = 0
        i = 0

        s1, e1 = intervals[0]
        while i + 1 < len(intervals):
            s2, e2 = intervals[i + 1]
            if s2 < e1:
                count += 1
            else:
                s1, e1 = intervals[i + 1]
            i += 1
        return count

        