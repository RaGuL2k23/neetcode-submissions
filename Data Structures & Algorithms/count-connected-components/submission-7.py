class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        adj = defaultdict(list)

        for u , v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = set()

        def rec(node , parent = None ):

            if node == parent :
                return 
            if  node in visited:
                # print(node,parent)
                return 
            # print(node , parent)
            visited.add(node)
            
            for nei in adj[node]:
                rec(nei , node)

        count = 0 

        for node in range(n):
            if node not in visited:
                rec(node)
                count+=1
        return count 