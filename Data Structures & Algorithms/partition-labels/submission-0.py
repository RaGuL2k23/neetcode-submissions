class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_idx = {}
        for i,c in enumerate(s):
            last_idx[c] = i 
        
        end = 0 
        i = 0 
        ans = []
        count =  0 
        for i in range(len(s)):
            count += 1 

            char = s[i]
            idx = last_idx[char]
            end = max(end , idx)

            if i == end:
                ans.append(count)
                count = 0 

        return ans 