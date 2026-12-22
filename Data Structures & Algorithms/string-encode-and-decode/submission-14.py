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
            no = 0
            j = i 
            while s[j] != '#':
                no = no * 10 + int(s[j])
                j+=1   # 4#neet    j = >1
            string = s[j+1:j+1+no]
            res.append(string)

            i=j+1+no
        return res 