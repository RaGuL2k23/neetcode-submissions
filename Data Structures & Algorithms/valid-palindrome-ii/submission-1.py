class Solution:
    def validPalindrome(self, s: str) -> bool:
        n = len(s)

        i = 0 
        j = n - 1 
        def isPal(l,r):
          while l < r :
            if s[l] != s[r] :
              return False 
            l += 1 
            r -= 1
          return True 

        while i < j :
          if s[i] != s[j] :
            return isPal(i+1 , j ) or isPal(i , j-1 )
              
          i += 1 
          j -= 1
          
        return True 

          