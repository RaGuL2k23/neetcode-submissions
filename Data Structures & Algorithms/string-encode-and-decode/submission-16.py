class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for st in strs:
            s += f'{len(st)}#{st}'
        return s 

    def decode(self, s: str) -> List[str]:
        arr = []
        if not s :
            return arr
        i = 0 
        
        while i < len(s):
            length = 0 
            while s[i] != '#':
                length = int(s[i]) + length * 10 
                i+=1 
            need = s[i+1:length+i+1]
            arr.append(need)
            i= length+i+1
        return arr 
        # 3#dkd
        # i=1 ; 2:5
        
        



