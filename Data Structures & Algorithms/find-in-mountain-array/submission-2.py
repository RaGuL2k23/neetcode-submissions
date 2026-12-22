class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()
        peak = -1
        low = 1
        high = n-2
        mine = n
        while low <= high :
            mid = (low + high)//2 
            left , mid_val , right = mountainArr.get(mid-1) , mountainArr.get(mid) , mountainArr.get(mid + 1)
            # print(low , high , mid)
            if left < mid_val and mid_val > right  :
                peak = mid
                break                 
            if mid_val <= left :
                high = mid -1
            else:
                low = mid + 1 
        if target == mountainArr.get(peak):
            mine = peak
        left_st = 0 
        left_end = peak - 1 
        right_st = peak + 1 
        right_end = n - 1

        def binarySearch(left , right , target , order = 'asc' ):
            
            mine = float('inf') 
            while left <= right :
                mid = (left + right) // 2 
                val = mountainArr.get(mid)
                if val == target:
                    mine = min(mid , mine)
                    right  =  mid - 1 
                elif order == 'desc':
                    if val > target:
                        left = mid + 1
                    else:
                        right = mid - 1 
                else:
                    if val < target :
                        left = mid + 1 
                    else :
                        right = mid - 1 
            return mine 
        left_ans = binarySearch(left_st , left_end , target )    
        right_ans = binarySearch(right_st,right_end,target ,'desc')
        
        mine = min(left_ans , right_ans , mine )
        if mine < n :
            return mine 

        return -1