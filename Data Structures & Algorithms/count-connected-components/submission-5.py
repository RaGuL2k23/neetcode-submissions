class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        class DSU :
            def __init__ (self, n ):
                self.parent = list(range(n))
                self.rank = [0]*(n)
            def find(self, x):
                if self.parent[x] == x:
                    return x
                
                self.parent[x] = self.find(self.parent[x])
                return self.parent[x]
            
            def unite(self, x, y):
                x_parent = self.find(x)
                y_parent = self.find(y)

                if x_parent == y_parent :
                    return False 
                if self.rank[x_parent] > self.rank[y_parent]:
                    self.parent[y_parent] = x_parent
                elif self.rank[x_parent] < self.rank[y_parent]:
                    self.parent[x_parent] = y_parent
                else:
                    self.parent[y_parent] = x_parent
                    self.rank[x_parent] += 1

                return True 
                
        dsu = DSU(n)
        res = n 
        for u,v in edges:
            if   dsu.unite(u,v) :
                res -= 1 # think it like a edge joining nodes 
        # there are n-1 edges for an acyclic graph 
        return res 
        # print(dsu.parent) 
        # return len(set(dsu.parent))
