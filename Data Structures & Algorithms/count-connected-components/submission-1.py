class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        class DSU:
            def __init__(self, n):
                self.parent = list(range(n))
                self.rank = [0] * n

            def find(self, x):
                if self.parent[x] != x:
                    self.parent[x] = self.find(self.parent[x])  # Path compression
                return self.parent[x]

            def unite(self, x, y):
                x_parent = self.find(x)
                y_parent = self.find(y)

                if x_parent == y_parent:
                    return False

                self.parent[y_parent] = x_parent
                return True

        dsu = DSU(n)

        for u, v in edges:
            dsu.unite(u, v)

        # Correctly count unique components by compressing paths
        return len(set(dsu.find(i) for i in range(n)))
