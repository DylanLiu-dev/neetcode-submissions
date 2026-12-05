"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # 1. sort by the first number
        # 2. check conflicts one by one
        intervals.sort(key=lambda i:i.start)
        n = len(intervals)
        for i in range(n-1):
            if intervals[i].end > intervals[i+1].start:
                return False
        return True