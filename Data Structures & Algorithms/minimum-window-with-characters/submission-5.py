class Solution:
    def minWindow(self, s: str, t: str) -> str:
        s_len , t_len = len(s) , len(t) 
        if t_len > s_len :
            return ''
        
        t_count = Counter(t)
        s_count = defaultdict(int)        
        
        needed_matches = len(t_count)        
        match = 0
        
        j = 0 
        i = 0
        res = ''
        while i < s_len :
            ch = s[i]
            s_count[ch] += 1 
            if s_count[ch] == t_count[ch]:
                match += 1 
            
            while j < i and match == needed_matches:
                if res == '' or i-j + 1  < len(res):
                    res = s[j:i+1]
                left_ch = s[j]
                j+=1
                if t_count[left_ch] == s_count[left_ch]:
                    match -= 1 
                    
                s_count[left_ch] -= 1 
            if match == needed_matches :
                if res == '' or i-j + 1  < len(res):
                    res = s[j:i+1]
            
            i+=1 

        return res 