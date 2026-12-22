class Solution:
    def subsets(self, arr: List[int]) -> List[List[int]]:
        l  = len(arr)
        ans = []
        for i in range(1 << l ):
          a = []
          for j in range(l):
            if i & 1 << j :
              a.append(arr[j])
          ans.append(a)
        print(ans)
        return ans 