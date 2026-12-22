from typing import List
from collections import defaultdict
import heapq

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # Step 1: Build the graph and in-degree
        adj = defaultdict(set)
        in_degree = {c: 0 for word in words for c in word}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            minLen = min(len(w1), len(w2))
            # Check for invalid case: prefix conflict
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            for j in range(minLen):
                if w1[j] != w2[j]:
                    if w2[j] not in adj[w1[j]]: # prevent increasing indegree b/w same nodes 
                        adj[w1[j]].add(w2[j])
                        in_degree[w2[j]] += 1
                    break

        # Step 2: Topological Sort (Kahn’s Algorithm with min-heap)
        min_heap = [c for c in in_degree if in_degree[c] == 0]
        # heapq.heapify(min_heap)
        res = []

        while min_heap:
            c = heapq.heappop(min_heap)
            res.append(c)
            for neighbor in adj[c]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    heapq.heappush(min_heap, neighbor)

        # If not all nodes are processed, there's a cycle
        if len(res) != len(in_degree):
            return ""

        return "".join(res)
