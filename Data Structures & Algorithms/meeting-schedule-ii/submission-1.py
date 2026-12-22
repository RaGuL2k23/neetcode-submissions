"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
 
        c = 0 
        start = sorted([x.start for x in intervals])
        end =  sorted([x.end for x in intervals])
        i = 0 
        j = 0 
        m = 0
        l = len(intervals)
        while i < l   :
            if start[i]< end[j]:
                i+=1
                c+=1 
            else:
                c-=1
                j+=1
            m = max(c,m)

 
        return m 