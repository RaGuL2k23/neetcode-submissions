class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # windowlength - maxfreq => minChar to change

        count = {}
        maxfreq = 0 
        l = 0 
        res = 0 
        for r  in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)
            maxfreq = max(maxfreq , count[s[r]]) # no problem if maxfreq stays same 
             #even after removing as res is already calc 
            

            if  r - l + 1 - maxfreq > k :
                count[s[l]] -= 1 
                l += 1 
            
            res = max(res , r - l + 1)
            
        return res
