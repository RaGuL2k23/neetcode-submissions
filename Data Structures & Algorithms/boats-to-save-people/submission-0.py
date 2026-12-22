class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        n = len(people)
        i = 0
        j = n-1 

        people.sort()
        totBoats = 0 
        while i < j :                          
            if people[i] == limit:
                i+=1
                totBoats += 1 
            elif people[j] == limit:
                j -= 1 
                totBoats += 1 
            elif people[i] + people[j] <= limit:
                i+=1 
                j-=1
                totBoats += 1 
            else:
                j-=1
                totBoats += 1 
        
        if i == j :
            totBoats += 1 
        return totBoats


