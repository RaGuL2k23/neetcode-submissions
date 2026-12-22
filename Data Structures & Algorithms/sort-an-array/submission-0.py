class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
                
        def mergeSort( arr ):
            if len(arr) <= 1 :
                return arr 
            
            mid = len(arr)//2 
            left = mergeSort(arr[:mid])
            right = mergeSort(arr[mid:])
            # print(left , right , end = "d ")
            return merge(left , right)


        def merge (left , right ):
            l , r = len(left ) , len(right)
            i = j = 0 
            arr = []
            while i < l and j < r :
                if left[i] < right[j]:
                    arr.append(left[i])
                    i+=1
                else :
                    arr.append(right[j])
                    j+=1 
            
            arr += left[i:]
            arr += right[j:]
            # print(arr)
            return arr 

        return mergeSort(nums)












