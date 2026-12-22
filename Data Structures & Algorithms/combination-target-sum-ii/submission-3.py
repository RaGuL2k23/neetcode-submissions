class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        candidates.sort()

        #[1,2,2,4,5,6,9]
        self.ans = []
        def rec(i,arr,tot) : 
            if tot == target:
                self.ans.append(arr)
                return 
            if i == len(candidates) :
                return 
            
            no = candidates[i]
            if no + tot <= target:
                rec(i+1, arr + [no] , tot + no )
            while i+1 < len(candidates) and candidates[i+1] == no :
                i+=1 
            rec(i+1, arr , tot)
        rec(0,[],0)
        return self.ans