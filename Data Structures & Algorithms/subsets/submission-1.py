class Solution:
    def subsets(self, arr: List[int]) -> List[List[int]]:
        l  = len(arr)
        ans = []
        subset = []
        def dfs(i):
            if i == l :
                print(subset , i )
                ans.append(subset.copy())
                return
            subset.append(arr[i])
            dfs(i + 1)

            subset.pop()
            dfs(i+1)
        dfs(0)
        return ans 

        # for i in range(1 << l ):
        #   a = []
        #   for j in range(l):
        #     if i & 1 << j :
        #       a.append(arr[j])
        #   ans.append(a)
        # print(ans)
        # return ans 