class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        adj = defaultdict(list)

        for u,v,t in times :
            adj[u].append((v,t)) 
        

        arr = [(0,k)]
        heapq.heapify(arr)

        visited = set()

        while arr :

            cur_time , node = heapq.heappop(arr)
            if node in visited:
                continue
            visited.add(node)
            if len(visited) == n :
                return cur_time
            for nei , time in adj[node]:
                if nei in visited:
                    continue
                new_time = cur_time + time 
                heapq.heappush(arr , (new_time , nei))
        
        return -1 


                
