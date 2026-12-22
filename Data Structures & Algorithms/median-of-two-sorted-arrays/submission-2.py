class Solution:
    def findMedianSortedArrays(self, A: List[int], B: List[int]) -> float:
        if len(B)  < len(A):
            A,B  = B , A 

        l = 0 ; r = len(A) - 1 
        tot = (len(A) + len(B))
        half = tot // 2 
        while True :
            i = (l+r) // 2 
            j = half - i - 2 # 0 index so - 2 

                        
            aleft = A[i] if i >=0  else float('-inf')
            aright = A[i+1] if i+1 < len(A)  else float('inf')
            bleft = B[j] if j>=0 else float('-inf')
            bright = B[j+1] if (j+1) < len(B) else float('inf')

            if aleft <= bright and bleft <= aright:
                if tot % 2:
                    return min(aright , bright) # left half is less than right half 
                    # therefore righthalf first(i.e min) is the eiddle element 
                return (max(aleft , bleft) + min(aright , bright)) / 2
            elif aleft > bright:
                
                r = i - 1 
            else:
                l = i + 1 

