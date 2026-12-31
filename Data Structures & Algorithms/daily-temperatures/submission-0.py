class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # monotonic index stack  --> values that remain to find higher value
        result = [0] * len(temperatures)

        for i in range(len(temperatures)):
            temp = temperatures[i]
            while stack and temperatures[stack[-1]] < temp:
                prev_index = stack.pop()
                result[prev_index] = i - prev_index
            stack.append(i)
        
        return result
            
        