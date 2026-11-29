class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # given: 1 sorted=start interval array + newinterval = single interval
        # 3 possible cases: 
        #   - new is strictly before < curr_interval
        #       - we've found exact placement for new
        #       - end early, append new, then rest of intervals
        #   - new is strictly after > curr_interval
        #       - append the current interval and continue comparing
        #   - new overlaps with curr (final possibility), update new by expanding start and end
        #       - NOTE: if new_s < curr_s no need to worry about leaking into prev intervals since if it overlapped we would've caught it already
        
        res = []
        s2, e2 = newInterval

        for i, (s1, e1) in enumerate(intervals):
            # case 1: new < curr
            if e2 < s1:
                res.append([s2, e2]) # NOTE: not always at the start, could be mid iteration
                return res + intervals[i::]
            # case 2: curr < new
            elif s2 > e1:
                res.append([s1, e1])
            # case 3: overlap + expand
            else:
                s2 = min(s1, s2)
                e2 = max(e1, e2)
        res.append([s2, e2]) # we've reached the end, append new
        return res



    

        