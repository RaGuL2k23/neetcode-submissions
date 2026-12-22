from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = Counter(nums)
        bucketSize   = max(count.values())
        bucket = [[] for _ in range(bucketSize + 1)]

        for no , freq in count.items():
            bucket[freq].append(no)

        res = []
        for freq in range(bucketSize , 0 , -1 ):
            if k == 0 :
                break 
            if len(bucket[freq]) != 0 :
                res.extend(bucket[freq][:k])
                k-= len(bucket[freq])
        return res 
            



