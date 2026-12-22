class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        visited = set()
        adj = defaultdict(list)
        for u , v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def rec(node ,parent = None ,  path = set()):

            if node in visited:
                print(node , parent , visited)
                return False  
            visited.add(node) 
            visited.add(node)
            for neighbor in adj[node]:
                if parent == neighbor:
                    continue # skip revisiting parent 
                
                val = rec(neighbor , node , path)
                if not val:
                    return False 

            return True 
        if not rec(0):
            return False 
        print(visited)
        return len(visited) == n 
          