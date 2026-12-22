class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        ans = [ ]
        st = set()
        l = len(candidates)
        for i in range(1 << l ):
          a = []
          sume = 0 
          for j in range(l):
            if i & 1 << j :
              sume+= candidates[j]
              if sume > target:
                break
              a.append(candidates[j])
          if sume == target and str(a) not in st:
            a.sort()
            st.add(str(a))
        return [eval(x) for x in st]