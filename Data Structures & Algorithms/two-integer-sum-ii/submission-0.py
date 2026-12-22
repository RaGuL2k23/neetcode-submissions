class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i,j = 0 , len(numbers)-1

        n =numbers 

        while i<j:
            t = n[i] + n[j] 
            if t > target:
                j-=1 
            elif t < target:
                i+=1 
            else:
                return [i+1,j+1]