class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hash_map = defaultdict(list)
        for st in strs :
            arr = [0] * 26 
            for ch in st:
                index = ord(ch) - ord('a')
                arr[index] += 1 
            hash_map[tuple(arr)].append(st)
        return list ( hash_map.values() )
        

