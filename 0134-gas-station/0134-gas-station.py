class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:

        current_gas = 0
        i = 0
        solution = 0
        while i < len(gas) - 1:
            current_gas += gas[i] - cost[i]

            if current_gas < 0:
                solution = i+1
                current_gas = 0

            i += 1

        if sum(gas) < sum(cost):
            return -1
        
        return solution
        