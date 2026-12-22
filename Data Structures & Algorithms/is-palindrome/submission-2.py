class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        s = s.lower()
        def isAlphaNumeric (ch):
            ch = ch.lower()
            ch = ord(ch)

            return (97 <= ch <= 122) or (48 <= ch <= 57 )

        while i<=j:
            if  not isAlphaNumeric(s[i]) :
                i+= 1 
                continue 
            if not isAlphaNumeric(s[j]) :
                j-=1
                continue
            if s[i] != s[j] :
                return False 
            else:
                i+=1 
                j-=1 

        return True 







            