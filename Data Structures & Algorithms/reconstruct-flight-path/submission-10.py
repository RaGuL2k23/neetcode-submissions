class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort()
        res = ["JFK"] # start with jfk
        adj = defaultdict(list)
        for src , dist in tickets:
            adj[src].append(dist)

        def dfs(v): # recursion so base case etc exist
            if v == '#':
                return 
            if len(res) == len(tickets) + 1 :# if path sucessfully visited all nodes and used all tickets(edges)
                return True 
            if len(adj[v]) == 0 : # no neighbors from there and its not a destination means 
                return False                           # we have chosen wrong itinerary
             
             # try with all neighbors of JFK i.e (starting node must be jfk)
            
            for i,nei in enumerate(adj[v]):
                t = nei 
                adj[v][i]= '#'
                res.append(nei)      # u have visited that node next 
                      # so ongoing itenary path(recursion) will not use it 
                if dfs(nei): return True # if path possible return True 
                res.pop()
                adj[v][i] = t
            return False #
        dfs("JFK")
        return res 