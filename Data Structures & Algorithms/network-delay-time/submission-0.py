class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        visit = set()
        minHeap = [(0 , k)] # weight will b priority 

        adj = defaultdict(list) 
        for u , v , w in times:
            adj[u].append((v,w))
        
        t=0
        while minHeap:
            print("minHeap")
            w1 , n1 = heapq.heappop(minHeap) # take the on eiwht shortes weight 
            print(n1)
            if n1 not in visit :
                visit.add(n1)
                t = w1 # the shortes time is when all nodes are visited or 
                        # when the last node is visited 
        
            # now visit its neighbors and push to minheap 
            # simpilear to bfs 
            for nei , w2 in adj[n1]:
                if nei not in visit:
                    heapq.heappush(minHeap , (w1 + w2 , nei ))
        return t if len(visit) == n else -1 