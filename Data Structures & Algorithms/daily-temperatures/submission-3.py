class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        arr temps, temps[i] = temp on ith day

        want to get new arr, result, where result[i] = # days after ith day before warmer day
        if no future warmer temp, set to 0 

        thoughts: 
            i recognize that I want to take advantage of the property of 
            monotonicity here - instead of allocating some memory or space to remember what temps occurred when
        my plan: 
            initialize an arr of len n to all 0s 
            ex: [0, 0, 0, 0, 0, 0, 0]

            so I'll create a stack
            stack = []

            then ill go thru each temperature 

            if the temperature on the top of the stack < then current temperature: 
                we do a while loop (while curr temp is still > then stack) and calculate the distance (indices dist) between them & 

            append on to stack

        '''
        n = len(temperatures)
        result = [0] * n 
        stack = []

        for i, temp in enumerate(temperatures): 
  
            while stack and stack[-1][0] < temp: 
                
                result[stack[-1][1]] = i - stack[-1][1]
                stack.pop()

            stack.append((temp, i))

        return result




