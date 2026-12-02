#if they over lap change so that start time is min start of both and end is max of both.
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []

        intervals.sort()
        merge = intervals[0]
        for i in range(1, len(intervals)):
            #no overlap
            if merge[1] < intervals[i][0]:
                res.append(merge)
                merge = intervals[i]
            #overlap
            else:
                start = min(merge[0], intervals[i][0])
                end = max(merge[1], intervals[i][1])
                merge = [start, end]
        res.append(merge)
        return res


        
