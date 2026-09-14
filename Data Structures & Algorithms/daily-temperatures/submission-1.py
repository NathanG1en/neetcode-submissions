class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        result = [0] * n 
        stack = []

        for ind, num in enumerate(temperatures):
            
            while stack and stack[-1][1] < num: 
                updating = stack.pop() 
                result[updating[0]] = abs(ind - updating[0])

            stack.append([ind, num])

        return result 