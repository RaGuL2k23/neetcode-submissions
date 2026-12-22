class TrieNode:
    def __init__(self):
        self.children = {}
        self.endWord = False 
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root 
        for c in word:
            if c not in cur.children:# ex for ab word 
                cur.children[c] = TrieNode()  # a -> b if not b create 
            cur = cur.children[c] #exist move next 
        cur.endWord = True 

    def search(self, word: str) -> bool:
        root = self.root 

        def dfs(word_index , cur):
            for i in range (word_index , len(word)): # range(not valid) word is ended 
                c = word[i]
                if c == '.':
                    for child in cur.children.values(): 
                        # normally we check if c in parent ? now . may be any 
                        # therefore skip checking . and check next value after . 
                        # if that char exists in any childrens of cur children . 
                        if dfs(i+1 , child ): # child as root 
                            return True
                    return False # no child makes till end ? False

                else:
                    if c not in cur.children:
                        return False
                    cur = cur.children[c]

            return cur.endWord

        return dfs(0 , root)
    


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)