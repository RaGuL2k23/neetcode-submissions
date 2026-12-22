class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res = [] 

        def rec(st,arr=[]  ):
            if st == len(s):
                res.append(arr)
                return
            for i in range(st,len(s)) :
                sub = s[st:i+1]

                if sub == sub[::-1]:
                    rec(i+1,arr+[sub])
               

        rec(0)
        return res 
