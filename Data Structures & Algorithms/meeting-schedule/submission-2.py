"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # nlogn
        # intervals.sort(key = lambda x: (x.start, x.end))
        # if not intervals:
        #     return True
        # py = intervals[0].end
        # for i in range(1, len(intervals)):
        #     x, y = intervals[i].start, intervals[i].end
        #     if py > x:
        #         return False
        #     py = y
        # return True

        # attempt at O(n) solution
        seen = set()
        for i in range(len(intervals)):
            x, y = intervals[i].start, intervals[i].end
            for j in range(x, y):
                if j in seen:
                    return False
                seen.add(j)
        return True