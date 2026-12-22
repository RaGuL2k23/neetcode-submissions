class Solution:
    def minWindow(self, s: str, t: str) -> str: 
        res = ''
        if not t or not s:
            return res 
        if len(s) < len(t):
            return res 
        l  = 0  
        t_counter = Counter(t)
        s_counter = Counter()
        required = len(t_counter)
        formed = 0 
        for r, c in enumerate(s):
            if c in t_counter: 
                  s_counter[c] += 1 
                  if t_counter[c] == s_counter[c]: # only increases upon complete freq match 
                      formed += 1 
                  while l <= r and formed == required:
                      length = r  - l + 1 
                      if not res or length < len(res) :
                          res = s[l:r+1]
                          if len(res) == len(t): # optional optimiztion 
                              return res 
                      char_l = s[l]
                      if char_l in t_counter:
                            s_counter[char_l] -= 1 
                            if s_counter[char_l] < t_counter[char_l] :
                                formed -= 1 
                          
                      l += 1 
        return res 
        
