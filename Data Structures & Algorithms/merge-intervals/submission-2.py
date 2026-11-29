class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # given 1 array of intervals
        res = []
        intervals.sort() # sorts by start time then end time for tie breakers, not needed specifically in this case

        for start, end in intervals: #tuple unpacking
            # check for overlap
            if res and start <= res[-1][1]: # if res is not empty + start overlaps with e2 = end time of last val
                # expand the end, by taking max
                res[-1][1] = max(end, res[-1][1])
            # otherwise non-overlapping, append directly
            else:
                res.append([start, end]) 
        return res
    # Time: O(nlogn) <- dominated by sorting time > iterating intervals O(n)