class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        n = len(arr)

        l = 0 
        r = n-1 
        while l < r :
            mid = (l+r) // 2             
            if arr[mid] < x :
                l = mid + 1 
            else:
                r = mid 
        idx = l 
        left , right = idx-1 , idx 

        res = []
        while len(res) < k :
            if left >= 0 and right < n :
                a,b = arr[left] , arr[right]
                if abs(a-x) < abs(b-x)  or (abs(a-x) == abs(b-x) and a < b ):
                    res.append(a)
                    left-=1
                else:
                    res.append(b)
                    right+=1
            elif left >= 0 :
                res.append(arr[left])
                left-=1
            else :
                res.append(arr[right])
                right+=1 
        return sorted(res)

