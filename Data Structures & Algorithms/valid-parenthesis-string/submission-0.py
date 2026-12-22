class Solution:
    def checkValidString(self, s: str) -> bool:
        left = [] 
        star = [] 
        for i,c in enumerate(s):
            if c == '(':
                left.append(i)
            elif c == '*':
                star.append(i)

            else:
                if not star and not left:#  ))))
                    return False 
                elif left:
                    left.pop() # pop if ) is present 
                else:
                    star.pop() # else use * as ) for poping
        
        while star and left :
            if left.pop() > star.pop(): # *( 
                                        # 0 1 whatever u put in place of *  str is invalid 
                return False
        return not left # no ( bracket remains 