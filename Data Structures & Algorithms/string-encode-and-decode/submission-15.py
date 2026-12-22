class Solution:
    def encode(self, strs: List[str]) -> str:
        s = ''
        for word in strs:
            s+= f'{len(word)}#{word}'
        return s 
    def decode(self, s: str) -> List[str]:
        i = 0 
        res = [] 
        while i < len(s):
            length =  0
            l = i 
            while s[l] != '#':
                length = length * 10 + int(s[l])
                l+=1 
            
            i = l+1 
            string = s[i:i+length] 
            res.append(string)
            i+= length  
        return res 

