class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # done by myself
        st = set()
        j = 0 
        maxe = 0
        for i,c in enumerate(s):
            while c in st:
                st.remove(s[j])
                j+=1
            st.add(c)
            maxe = max(maxe , len(st))
        return maxe 

