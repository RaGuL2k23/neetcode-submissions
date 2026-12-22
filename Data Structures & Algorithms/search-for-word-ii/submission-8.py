class Node:
    def __init__(self):

        self.children = {}
        self.word = None 

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        self.root = Node()

        def add(word):
            root = self.root

            for ch in word:
                if ch not in root.children:
                    root.children[ch] = Node()
                root = root.children[ch]
            root.word = word
        for word in words:
            add(word)
        
        row = len(board)
        col = len(board[0])

        res = []
        def dfs(i,j, node , s ):
            if node.word:
                res.append(node.word)
                node.word = None
            original = board[i][j]
            board[i][j] = "#"


            for r , c in [(0,1) , (0,-1) , (1,0) , (-1,0)]:
                dr = i + r 
                dc = j + c 
                if dr < 0 or dr >= row or dc < 0 or dc >= col \
                :
                    continue 
                ch = board[dr][dc]
               
                if ch == "#" or  board[dr][dc] not in node.children:
                    continue
                
              
                child = node.children[ch] 
                
                dfs(dr , dc , child , s+ch)

            board[i][j] = original



        for i in range(row):
            for j in range(col):      
                ch = board[i][j]
                if ch in self.root.children:
                    dfs(i,j , self.root.children[ch] ,ch )
       
        return res 

