class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        arr = [(gas[i] - cost[i]) for i in range(len(gas))]
        total = cur_sum = start = 0 
        for i in range(len(gas)):
            total += arr[i]
            cur_sum += arr[i]

            if cur_sum <  0:
                start = i+1
                cur_sum = 0 
        return start if total >= 0 else -1 