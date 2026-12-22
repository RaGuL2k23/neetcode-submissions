class Node ():
    def __init__(self, val = None):
        self.val = val 
        self.isEnd = False
        self.child = {}

class WordDictionary:         
    def __init__(self):
        self.root = Node('')

    def addWord(self, word: str) -> None:
        cur = self.root 
        for c in word:
            if c not in cur.child:
                cur.child[c] = Node(c)
            cur = cur.child[c]
        cur.isEnd = True 
             

    def search(self, word: str) -> bool:
      cur = self.root 
      print(word)
      def dfs(index , cur ):
          if index == len(word)  :
              return cur.isEnd 
          val = word[index]
              
          if val  == '.':
              for k , node in cur.child.items(): 
                  if dfs(index + 1 , node):
                      return True 
                  
          if val not in cur.child:
              return False
          return dfs(index+1 , cur.child[val])
      return dfs(0,cur) # h 
        
