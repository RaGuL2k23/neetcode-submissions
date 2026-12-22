class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pro = 1
        zero_count = 0
        
        for no in nums:
            if no == 0:
                zero_count += 1
            else:
                pro *= no

        ans = []
        for no in nums:
            if zero_count > 1:
                ans.append(0)
            elif zero_count == 1:
                if no == 0:
                    ans.append(pro)
                else:
                    ans.append(0)
            else:
                ans.append(pro // no)
                
        return ans
