class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        arr = zip(gas,cost)
        total_gas = sum(gas) 
        total_cost = sum(cost) 

        if total_cost > total_gas:
            return -1 

        
        remaining_gas = 0 
        last_index = None 
        for i,d in enumerate(arr):
            if  last_index is None :
                last_index = i
            # gas_t += d[0]
            # cos_t += d[1] 
            remaining_gas += d[0] - d[1] 
            # print(remaining_gas,d , last_index , i)
            if remaining_gas < 0 :
                remaining_gas = 0 
                last_index = None   

            
            # if cos_t > gas_t:
        return ( last_index if last_index is not None   else -1 )
