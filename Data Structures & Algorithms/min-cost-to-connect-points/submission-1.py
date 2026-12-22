
class DSU: # O(E log E) E=> edges 
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j: #modified to check same parents 
            if self.rank[root_i] < self.rank[root_j]:
                self.parent[root_i] = root_j
            elif self.rank[root_i] > self.rank[root_j]:
                self.parent[root_j] = root_i
            else:
                self.parent[root_j] = root_i
                self.rank[root_i] += 1
            return True
        return False

class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        if n <= 1:
            return 0

        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                cost = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                edges.append((cost, i, j))

        edges.sort(key=lambda x: x[0])  # Sort edges by cost

        dsu = DSU(n)
        min_cost = 0
        edges_count = 0

        for cost, u, v in edges:
            if dsu.union(u, v):
                min_cost += cost
                edges_count += 1
                if edges_count == n - 1: # minimum spanning tree formed 
                    break

        return min_cost


# class Solution:
#     def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # can be done by kruskal which is just 
        # sorting with DSU (check for same parents instead simple )

        # here we go with prims algorithm  
        # we need to find the MST minimum spanning tree  
        # prims algo  
        # minHeap ,  idea is as in theory 
        # start from any node 
        # visit the neighboring node with minimum weight 


        # N = len(points) # O(E log V)    
        # adj = {i:[] for i in range(N)}
        # for i in range(N):
        #     cost1 = [points[i][0] ,points[i][1] ]
        #     for j in range(i+1,N):
        #         cost2 = [points[j][0] ,points[j][1] ]
        #         tot = (  abs(cost1[0] - cost2[0]) + abs(cost1[1] - cost2[1])   )
        #         adj[i].append((tot , j))
        #         adj[j].append((tot , i))
        
        # minHeap = [(0  , 0)] # cost,node 
        # visit = set()  
        # min_cost = 0 
        # while len(visit) < N:
        #     cost , node = heapq.heappop(minHeap)
        #     if node in visit:
        #         continue 
        #     min_cost += cost
        #     visit.add(node)  
            
        #     for weight , nei in adj[node]: # add un-visited neighbors to minHeap 
        #         if nei not in visit:
        #             heapq.heappush(minHeap , (weight , nei )) 
        # return min_cost