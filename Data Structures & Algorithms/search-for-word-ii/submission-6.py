from  typing import List

class Node:
    def __init__(self):
        self.isEnd = False
        self.child = {}

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        self.root = Node()
        
        row , col = len(board) , len(board[0])
        
        for i,  word in enumerate(words) :
            self.add_word(word,i)
            
        directions = [ (1,0) , (0, 1) , (0 , -1) , (-1 , 0) ]
        res = []
        def dfs(x, y , node):
          # print(node.isEnd)
          if node.isEnd != False:
              index = node.isEnd[0]
              
              res.append( words[index] )
              node.isEnd = False 
              if not node.child:
                  node = None 
                  return  
          for dx , dy in directions:
            
              dx += x ; dy += y 
              if dx < 0 or dy < 0 or dx >= row or dy >= col or  board[dx][dy] == '#' or board[dx][dy] not in node.child :
                  continue
              
        
              val = board[dx][dy]
              board[dx][dy] = '#'
              
              dfs(dx , dy ,node.child[val])
                  
              board[dx][dy] = val 
              
        
        cur = self.root 
        for x in range(row):
            for y in range(col):
                val = board[x][y]
                if val in  cur.child: 
                    board[x][y] = '#'
                    dfs(x , y , cur.child[val])
                    board[x][y] = val 
              
        return res 
        
    def add_word(self, word , index):
        cur = self.root 
        
        for c in word:
            if c not in cur.child:
                cur.child[c] = Node()
            cur = cur.child[c]
        cur.isEnd =[ index ]