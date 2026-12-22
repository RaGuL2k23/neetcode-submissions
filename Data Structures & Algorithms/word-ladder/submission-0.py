class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        """ idea is that u can use any word in wordList to arrive at endWord but 
                = while chosing or moving forward the word u chose should be differing 
                   atmost by one in same index and then it will have another neighbors of 
                    same rule 
                = so u build adjacency list with those and using bfs find the one with 
                    shortest path to reach the endWord starting from the beginWord. 
        """
        if endWord not in wordList:
            return 0 

        adj = defaultdict(list)
        wordList.append(beginWord)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + '*' + word[j+1:] # like h*t *ot ho* for ho;
                        # stores all words which are differing by one char 
                adj[pattern].append(word)
                
        visit = set([beginWord])
        q = deque([beginWord])
        res = 0 
        while q :
            res += 1 
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res 
                for j in range(len(word)):
                    pattern = word[:j] + '*' + word[j+1:]
                    for neiWord in adj[pattern]:
                        if neiWord not in visit:
                            visit.add(neiWord)
                            q.append(neiWord)
        return 0 
