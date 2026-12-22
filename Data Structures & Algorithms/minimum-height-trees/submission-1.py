class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:

        graph = defaultdict(set)
        if not edges:
            return [0]
        for x , y in edges :
            graph[x].add(y)
            graph[y].add(x)
        arr = []
        for key in graph:
            if len(graph[key]) <= 1 :
                arr.append(key)

        q = deque(arr)
        remaining = n 
        while remaining > 2 :

            size = len(q)
            remaining -= size
            for _ in range(size):
                leaf = q.popleft()

                leaf_nei = next( iter(graph[leaf]) ) 
                graph[leaf_nei].remove(leaf)
                
                if len(graph[leaf_nei]) == 1 :
                    q.append(leaf_nei)
        return list(q)

