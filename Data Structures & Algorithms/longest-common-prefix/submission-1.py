class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # strs.sort(key = lambda x : len(x))
        first  = strs[0]
        maxLen = len( min(strs , key = lambda x : len(x)) )
        for ch in strs :
            for i in range(maxLen):
                if ch[i] != first[i]:
                    maxLen = i 
                    break

        return first[:maxLen ]
            