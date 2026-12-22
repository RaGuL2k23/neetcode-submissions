class Solution:
    def longestPalindrome(self, s: str) -> str:
        def find(s, isEvenLen):
            resLen = 0
            res = ''
            N = len(s)
            for i in range(N):
                l, r = i, i
                if isEvenLen:
                    r = i + 1
                ss = s[l:r+1]
                while l >= 0 and r < N and ss == ss[::-1]:
                    if (r - l + 1) > resLen:
                        res = s[l:r + 1]
                        resLen = r - l + 1
                    l -= 1
                    r += 1
                    ss = s[l:r+1]
            return res

        # Check for both odd and even length palindromes and return the longer one
        palindrome_odd = find(s, False)
        palindrome_even = find(s, True)

        if len(palindrome_even) > len(palindrome_odd):
            return palindrome_even
        else:
            return palindrome_odd