class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        

        q = deque([beginWord])
        m = len(beginWord)
        wordList = set(wordList)
        count = 0 
        while q:
            count += 1 
            print(q)
            for _ in range(len(q)):
                node = q.popleft()
                if node == endWord:
                    return count
                for i in range(m):
                    for j in range(26):
                        ch_ascii = j + 97 
                        ch = chr(ch_ascii)
                        st = node[:i] + ch + node[i+1:]
                        # print(st)
                        if st in wordList:
                            q.append(st)
                            wordList.remove(st)
        return 0
