class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        
        rank = {}

        for i in range(26):
            rank[order[i]] = i 

        n = len(words)

        for i in range(1,n):
            w1 = words[i-1]
            w2 = words[i]

            minLength = min(len(w1),len(w2))
            n1,n2 = len(w1) , len(w2)
            j= 0
            isNotValid = True 
            for j in range(minLength):
                if w1[j] == w2[j]:
                    continue 
                elif rank[w2[j]] > rank[w1[j]] :
                    isNotValid = False 
                    break                     
                elif rank[w2[j]] < rank[w1[j]] :
                    # print(w1,w2 , w1[j], w2[j] , rank[w1[j]] ,rank[w2[j]])
                    return False  
            if isNotValid and  n1 > n2 :
                print(w1,w2,n1,n2,j)
                return False 
        
        return True 