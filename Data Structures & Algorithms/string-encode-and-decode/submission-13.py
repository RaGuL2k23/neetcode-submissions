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
            j = i
            rng = ''
            while s[j] != '#':
                rng += s[j]
                j += 1 
            #1#s kjdfs...
            string = s[j+1:j+1+int(rng)]
            res.append(string) # 2#sd full = j+1 (j=1) + 1 = 2  2:3
            i  = j+1+len(string)           

        return res