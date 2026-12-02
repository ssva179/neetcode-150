#find "start" of overlap then deal same way as merge
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        
        newStart = newInterval[0]
        newEnd = newInterval[1]

        for i in range(len(intervals)):
            #no overlap yet new interval comes later
            if newStart > intervals[i][1]:
                res.append(intervals[i])
            #no more overlap
            elif newEnd < intervals[i][0]:
                res.append([newStart, newEnd])
                return res + intervals[i:]
            #merge overlaps
            else:
                newStart = min(newStart, intervals[i][0])
                newEnd = max(newEnd, intervals[i][1])
        res.append([newStart, newEnd])
        return res


        
