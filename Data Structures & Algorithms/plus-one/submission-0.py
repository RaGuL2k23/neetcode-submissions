class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        c  = 1
        l = len(digits)
        no = digits 
        for i in range(l-1 , -1 , -1 ):
            no[i] += c 
            if i == l-2 and c == 0:
                return no
            if no[i] < 10:
                c = 0 
            else:
                c = 1 
                no[i] =  0 
                # no[i] = no[i] % 10 
             
        if c > 0 :
            digits.insert(0 , 1)
        return digits 
