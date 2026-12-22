class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # idea is 
        # - start from the most frequent task is effective to less idle time 
        # - make the tasks to wait in queue for the time to go to ready state (heap)
        # or simply , here priority is frequency 
        count = Counter(tasks)
        maxH = [- t for t in count.values()]
        heapq.heapify(maxH)
        q = deque()
        time = 0 
        while maxH or q:
            time += 1 
            if maxH :
                timeToRun = heapq.heappop(maxH) + 1
                if timeToRun != 0 :
                    q.append((timeToRun , time + n) )

            if q and q[0][1] == time:
                heapq.heappush(maxH , q.popleft()[0])
            


        return time