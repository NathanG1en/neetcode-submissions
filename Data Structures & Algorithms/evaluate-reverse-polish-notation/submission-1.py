class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        '''
        stack = []
        [1, 2] -> we get to an operator, then pop everything off, evaluate, then put that back on stack

        [3]

        [3, 3]
        3*3 = 9
        [9]
        [9, 4]
        9 - 4 = 5
        [5]

        at the end of the jawn, then we just return stack[0]

        '''
        def perform_operations(operator, numbers):
            if operator == '+':
                return sum(numbers)
            if operator == '-':
                return numbers[1] - numbers[0]
            if operator == '*': 
                return numbers[1] * numbers[0]
            if operator == '/':
                return numbers[1] / numbers[0]

        stack = []
        operators = set(['+', '-', '*', '/'])
        for token in tokens:
            if token in operators: 
                numbers = []
                for i in range(2): 
                    numbers.append(int(stack.pop()))
                stack.append(perform_operations(token, numbers))
            else:
                stack.append(token)

        return int(stack[0])
                    


            