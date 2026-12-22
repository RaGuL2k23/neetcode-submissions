# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        left = 1 
        right = n 
        
        while  True :
            pick = ( left + right ) // 2 
            x = guess(pick)
            print(x , pick )
            if x == -1 :                  #
                right = pick - 1
            elif x == 1:
                left = pick + 1 
            else:
                return pick 
            # break 
            



        
