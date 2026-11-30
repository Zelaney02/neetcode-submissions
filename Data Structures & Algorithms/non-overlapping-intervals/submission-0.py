class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # given: an array of overlapping intervals, UNSORTED
        # want: min # of intervals removed until disjoint
        # method: sort by end time      intervals.sort(key=lambda x: x[1])
        # why: sorting by end time gives the most room for future intervals, yes but how do we knwo which interval to remove? -> track the state of the array, do i really not need to sort by star time after??  i would need to figure out which ones to keep, we'd defo want to keep the smaller interval onesso have a result array and start with the interval that has max end and max start, ofc this is greedy method so what makes this greedy? well we wouldalways take the smallest interval (least chance of overlap), we check start time with the endtime of 
        # idk why i assumed to start with the end time descending, but we should start with the end time ascendining and take the largest start value (but lowk the first elem doesnt matter) b/c e1 > s1 and e1 < e2, so basically we do if s2 >= e1, then we keep it, otherwise skip interval
        # are there any edge cases?

        intervals.sort(key=lambda x:x[1])
        count = 0 # assuming greedy will always give you the min
        # don't need to output the valid intervals, so only need to track s1,e1,s2,e2
        # always take the first elem
        i = 0
        
        s1, e1 = intervals[0] # kinda like a 2 pointer problem, track the prev and curr, this is prev

        while i < len(intervals) - 1:
            s2, e2 = intervals[i + 1]
            if s2 < e1: # this is invalid
                count += 1
            else:
                # update prev valid
                s1, e1 = intervals[i + 1]
            i += 1
        return count

