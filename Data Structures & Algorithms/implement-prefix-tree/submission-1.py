class Node ():
    def __init__(self, val = None):
        self.val = val 
        self.isEnd = False
        self.child = {}
class PrefixTree:

    def __init__(self):
        self.root = Node("")
        
    def insert(self, word: str) -> None:
        cur = self.root 
        for c in word:
            if c not in cur.child:
                cur.child[c] = Node(c) 
            cur = cur.child[c]
        cur.isEnd = True 
        
                

    def search(self, word: str) -> bool:
      cur = self.root 
      for c in word :
          if c  in cur.child:
              cur = cur.child[c]
          else:
              return False 
      return cur.isEnd 
          
        

    def startsWith(self, prefix: str) -> bool:
      cur = self.root
      # print(cur.child )
      for c in prefix :
          if c   in cur.child:
              cur = cur.child[c]
          else: 
              return False
      return True 
        