"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        #did not know how to do this lambda thing
        intervals.sort(key=lambda i: i.start)
        first = intervals[0]
        for i in range(1, len(intervals)):
            if first.end > intervals[i].start:
                return False
            first = intervals[i]
        return True

