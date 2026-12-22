class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        obj = {
            '{':'}',
            '[':']',
            '(':')'
        }
        for c in s:
            if c in obj:
                stack.append(c)
            else:
                if not stack:
                    return False 
                open_char = stack.pop()
                if obj[open_char] != c :
                    return False 
        if stack:
            return False 
        return True 