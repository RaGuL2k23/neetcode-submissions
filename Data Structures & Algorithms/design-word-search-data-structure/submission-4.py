class Node :
    def __init__(self):
        self.children = {}
        self.isWord = False
class WordDictionary:

    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        root = self.root
        for ch in word:
            if ch not in root.children:
                root.children[ch] = Node()
            root = root.children[ch]
        root.isWord = True 
        
    def search(self, word: str) -> bool:

        def dfs(node , i ):
            if i == len(word):
                return node.isWord
            ch = word[i]

            if ch != '.':
                if ch not in node.children:
                    return False 
                return dfs(node.children[ch],i+1) 
            else:
                for key in node.children:
                    if dfs(node.children[key] , i+1):
                        return True 
            
            return False 

        return dfs(self.root,0)
        
