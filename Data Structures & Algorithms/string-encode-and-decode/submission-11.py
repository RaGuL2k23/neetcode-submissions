class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for i in range(len(strs)):
            s+= f'{ len(strs[i]) }#{strs[i]}'
        return s 
    def decode(self, s: str) -> List[str]:
        res , i = [] , 0 
        while i < len(s):
            j = i 
            while s[j] != '#':
                j+=1  #skip though and find # 
            length = int(s[i:j]) # length (no) found no may be of many digits 
            res.append(s[j+1:j+1 + length])
            i = j+1 + length
             
        return res 