from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        # Character frequency counters
        s1Count = defaultdict(int)
        s2Count = defaultdict(int)

        # Fill the counts for s1 and the first window of s2
        for i in range(len(s1)):
            s1Count[s1[i]] += 1
            s2Count[s2[i]] += 1

        # Initialize match count
        match = 0
        for char in s1Count:
            if s1Count[char] == s2Count[char]:
                match += 1

        l = 0
        for r in range(len(s1), len(s2)):
            if match == len(s1Count):
                return True

            # Add character at right end (expand window)
            index_right = s2[r]
            s2Count[index_right] += 1
            if index_right in s1Count:
                if s2Count[index_right] == s1Count[index_right]:
                    match += 1
                elif s2Count[index_right] == s1Count[index_right] + 1:
                    match -= 1

            # Remove character at left end (shrink window)
            index_left = s2[l]
            s2Count[index_left] -= 1
            if index_left in s1Count:
                if s2Count[index_left] == s1Count[index_left]:
                    match += 1
                elif s2Count[index_left] == s1Count[index_left] - 1:
                    match -= 1

            l += 1

        # Final check after last window
        return match == len(s1Count)
