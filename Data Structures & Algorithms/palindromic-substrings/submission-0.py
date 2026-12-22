class Solution:
    def countSubstrings(self, s: str) -> int:
        def find(s , checkForEvenPall):
            N = len(s) 
            cnt = 0  
            for i in range(N):
                l , r = i , (i +1 if checkForEvenPall else i )
                ss = s[l: r+1]
                while l >= 0 and r < N and ss == ss[::-1]:
                    cnt+=1 
                    l-=1 
                    r+=1 
                    ss = s[ l : r+1 ]
            return cnt 

        palindrome_odd = find(s, False)
        palindrome_even = find(s, True)
        print(palindrome_odd)
        print(palindrome_even)
        return  palindrome_odd + palindrome_even  