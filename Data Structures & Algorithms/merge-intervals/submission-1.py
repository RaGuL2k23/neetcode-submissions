class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x : x[0])
        res = [] 
        # print(intervals)
        newInterval = intervals[-1]
        for  i in range(1,len(intervals)):
          interval = intervals[i-1]  
          newInterval = intervals[i]

          if interval[1] < newInterval[0]:
            res.append(interval)
          else:
            newInterval = [min(interval[0] , newInterval[0]) , max(interval[1],newInterval[1])]
            intervals[i] = newInterval 
            # print(newInterval)
            # res.append(intervals[i-1])
          # if interval[0] ==  newInterval[0] :
        # print(intervals , newInterval,interval)
        res.append(newInterval)
        return res 