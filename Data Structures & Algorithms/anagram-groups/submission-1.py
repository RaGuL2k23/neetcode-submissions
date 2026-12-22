class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hash_map = {}
        for word in strs :
            arr = [0] * 26 # new for each word 
            for w in word:
        	    arr[ord(w) - ord('a') ] += 1 # key creating 
            key = tuple(arr)
            if key in hash_map:
        	    hash_map[key].append(word) 
            else:
        	    hash_map[key] = [word]
        return list(hash_map.values()) 

