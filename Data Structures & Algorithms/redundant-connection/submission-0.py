class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        class Dsu :
            def __init__(self,n):
                self.parent = [i for i in range(n+1)] 
                # self.rank = [0]*(n+1)
            def find(self , x):
                if self.parent[x] == x:
                    return x 
                self.parent[x] = self.find(self.parent[x])
                return self.parent[x] 
            
            def unite(self  , x , y):
                x_par = self.find(x)
                y_par = self.find(y)

                if x_par == y_par: return False 
                
                self.parent[y_par] = x_par
                return True 
        dsu = Dsu(n)
        for u, v in edges:
            if not dsu.unite(u,v): # sampe parent means cycle is formed 
                return [u,v]
        return []
