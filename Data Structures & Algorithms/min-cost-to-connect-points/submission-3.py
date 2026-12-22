class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        edges = []
        costs = {}
       
        n = len(points)
        for i in range(n):
            p1 = points[i]
            for j in range(i+1,n):
                p2 = points[j] 
                key  =  p1+p2 
                xi,yi = p1 
                xj,yj = p2 
                dist = abs(xi-xj) + abs(yi-yj)
                edges.append((dist,i,j))
        
        edges.sort()
        # print(edges)
        class DSU:
            def __init__(self,n) -> None:
                self.parent = [i for i in range(n+1)]
            def findParent(self,node):
                if self.parent[node] != node:
                    self.parent[node] = self.findParent(self.parent[node])
                return self.parent[node]

            def merge(self,x,y):
                x_parent = self.findParent(x)
                y_parent = self.findParent(y)
                if x_parent == y_parent:
                    return 
                self.parent[x_parent] = y_parent
                return True 
        
        dsu = DSU(n)
        total = 0 

        for dist , x , y in edges:
            if dsu.merge(x,y):
                total += dist 
        return total 
                
