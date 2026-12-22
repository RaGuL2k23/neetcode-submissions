
class Solution:
    """
    @param words: a list of words
    @return: a string which is correct order
    """
    def foreignDictionary(self, words: List[str]) -> str:
        # Write your code here
        adj= {c:set() for w in words for c in w}

        for i in range(len(words)-1):
            w1,w2 = words[i] , words[i+1]
            if len(w1) > len(w2) and w1[:len(w2)] == w2:
                return ''
            # make neighbors for current word as cur word is lesser (than w2 word)
            for j in range(min(len(w1),len(w2))):
                if w1[j] != w2[j]: # therfore w1's j is smaller than w2's j 
                    adj[w1[j]].add(w2[j])
                    # adj[w2[j]].add(w1[j]) # order reversed to avoid reversing 
                    break            # i+1 is less than i for this 
                                    # or neighbors are those lesser in lexiography
        

        # begin topological sorting 
        # using dfs 
        #postorder they say 

        #cycle here refers to loop such as a => b => c => a(cycle)
        # c cant be less than a 

        # insted of using 2 sets cycle and done 

        visit = cycle = {} # visit[node] = False|| True 
            # False means visited not in cycle
            # True means visited and in cycle
        res = []
        def dfs(node):    
            if node in visit:
                return visit[node]
            visit[node] = True
            for nei in adj[node]: # next greater alphabets (nei) than cur node 
                if dfs(nei):
                    return True # end as cycle is formed 
            visit[node] = False # that node has no cycles 
            res.append(node)
            return False
        
        for chr in adj: # all alphabets
            if dfs(chr):return '' # if cycle has formed 
        
        return ''.join(res )[::-1]
