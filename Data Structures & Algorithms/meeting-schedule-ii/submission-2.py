"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # you could have a bunch of nested conflicts, as soon as you see a new conflict you have to add a new day
        # maybe sort, and compare prev with curr, if conflict, add to res
        # doesn't always work though, could overcount days you need
        # a meeting conflicts when its start time is between an interval
        # if that happens, you need another day for those two
        # # days = max # simultaneous meetings happening. Track all meetings happening @ same time
        # use minheap to track end time, set res = max(res, len(heap))
        start = [s.start for s in intervals]
        end = [s.end for s in intervals]
        start.sort()
        end.sort()
        s, e = 0, 0
        res = 0
        curr = 0
        while s < len(intervals) and e < len(intervals):
            if start[s] < end[e]: # we started a new meeting, new day needed
                s += 1
                curr += 1
                res = max(res, curr)
            else: # time to end a meeting 
                curr -= 1
                e += 1
        return res
