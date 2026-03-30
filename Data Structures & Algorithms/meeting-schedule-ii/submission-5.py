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
        # if you put it on a number line, you start new day when you hit a new start, 
        # and remove a day when you finish a meeting. So have two arrays, one for start and end, and maintain two ptrs
        # start = [s.start for s in intervals]
        # end = [s.end for s in intervals]
        # start.sort()
        # end.sort()
        # s, e = 0, 0
        # res = 0
        # curr = 0
        # while s < len(intervals) and e < len(intervals):
        #     if start[s] < end[e]: # we started a new meeting, new day needed
        #         s += 1
        #         curr += 1
        #         res = max(res, curr)
        #     else: # time to end a meeting 
        #         curr -= 1
        #         e += 1
        # return res
        

        # another approach
        # we want the min number of rooms
        # when a meeting start @ or after the end time of another meeting, you can share the same room
        # track end times in a minheap. if heap[0] < start of curr, then you can share room.
        # the max # items in the heap is the result

        intervals.sort(key = lambda x: (x.start, x.end))
        heap = []
        res = 0
        for i in intervals:
            x, y = i.start, i.end
            if heap and heap[0] <= x: # you don't have to share a room, so remove that room
                heapq.heappop(heap)
            heapq.heappush(heap, y)
            res = max(res, len(heap))
        return res




