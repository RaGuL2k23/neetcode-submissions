class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        class Dsu():
            def __init__(self,n) -> None:
                self.parent = [i for i in range(n+1)]
            
            def find(self,x):
                if x != self.parent[x]:
                    self.parent[x] = self.find(self.parent[x])
                return self.parent[x]
            
            def merge(self, x , y):
                parent_x = self.find(x)
                parent_y = self.find(y)

                if parent_x == parent_y:
                    return False 
                self.parent[parent_x] = parent_y
                return True 
        dsu = Dsu(len(edges))

        for u , v in edges:
            if not dsu.merge(u,v):
                return([u,v])