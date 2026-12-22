class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        c = 0
        interval = intervals[0]
        for i in range(1, len(intervals)):
        
          newInterval = intervals[i]



          if newInterval[0] < interval[1] :
                c += 1
                interval[1] = min(newInterval[1] , interval[1])
          else:
            interval = intervals[i]  


        return (c)
