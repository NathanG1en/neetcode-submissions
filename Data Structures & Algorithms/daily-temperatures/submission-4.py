class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        input(s): temperatures - arr[ints]
        output(s): array that holds the # days where there's a warmer temp - arr[ints]
        plan: 
            so we are going to want to use a stack to remember the temperatures, because we don't
            want to loop over and over again

            so we're going to want to take advantage of monotonicty here, our stack should alwasy be decreasing
            because we want something like this

            [30]
            [38]
            38, 30 
            38, 36

            result: [1, _, 1]
        '''

        stack = []
        n = len(temperatures)
        result = [0] * n 
        for i, temp in enumerate(temperatures): 

            while stack and temp > stack[-1][0]: 
                curr_temp, curr_ind = stack.pop()

                result[curr_ind] = i - curr_ind

            stack.append((temp, i))

        return result 