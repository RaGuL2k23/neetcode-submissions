class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEndWord = False 
class Trie :
    def __init__(self):
        self.root = TrieNode()
    def addWord(self, word ):
        cur = self.root 
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c] 
        cur.isEndWord = True 
    def removeWord(self , word):
        cur = self.root 
        for c in word:
            # if a char has no children , it is the end char of a word 
            if len(cur.children[c].children) == 0 :
                del  cur.children[c]
                return 
            cur = cur.children[c]
        
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        for word in words:
            trie.addWord(word)
        rows , columns = len(board) , len(board[0])
        visit = set() ; res = [] 
        # idea is do dfs on each cell of board 
        # as u traverse if any word is found add them to result 
        # remove that word from trie 
        def dfs(r , c , node , word ):
            if ( 
                 r < 0 or c < 0 or r == rows or c == columns or  board[r][c] is None 
                 or board[r][c] not in node.children 
                  ):
                  return 
            temp = board[r][c]
            char = board[r][c]
            board[r][c] = None 
            word += char
            node = node.children[char]
            # print(word)
            if node.isEndWord:
                res.append(word)
                node.isEndWord = False # prevents additional adding 
                trie.removeWord(word) # remove completely if it has no further children 

            dfs(r + 1 , c ,node , word)
            dfs(r , c + 1 ,node , word)
            dfs(r , c - 1, node , word)
            dfs(r - 1, c , node , word)    

            board[r][c] = temp

        for r in range(rows):
            for c in range(columns):
                dfs(r, c , trie.root , '')

        return res 