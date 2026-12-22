class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1  , n2 = len(s1) , len(s2)
        if n2 < n1:
            return False 
        
        freq1 = {chr(ord('a') + i): 0 for i in range(26)}
        freq2 = {chr(ord('a') + i): 0 for i in range(26)}


        for i in range(n1):

            freq1[s1[i]] += 1 
            freq2[s2[i]] += 1 
        
        match = 0
        for ch in freq1 :
            if freq1[ch] == freq2[ch] :
                match += 1
          
        i = n1 
        j = 0
        print(freq1 , match)
        while i < n2 : 
            if match == 26 : 
                break 
            left_ch = s2[j]
            right_ch = s2[i]

            if freq1[left_ch] == freq2[left_ch]:
                match -= 1 
            if freq1[right_ch] == freq2[right_ch]:
                match -= 1 
            print(match, left_ch, freq1[left_ch] , freq2[left_ch])
            freq2[left_ch]  -= 1
            freq2[right_ch] += 1 
            if freq1[left_ch] == freq2[left_ch] :
                match += 1 
            if freq1[right_ch] == freq2[right_ch]:
                match += 1 
            
            j+=1
            i+=1
            
        return match == 26
