class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        '''
        +, -, *, / 

        [1, 2, +]

        stack[1, 2, +]
        [3, 3, *]
        [9, 4, -]
        [5]
        '''
        def operation_helper(operator, numbers): 
            numbers[0], numbers[1] = int(numbers[0]), int(numbers[1])
            if operator == '+': 
                return numbers[0] + numbers[1]
            if operator == '-': 
                return numbers[1] - numbers[0]
            if operator == '*': 
                return numbers[0] * numbers[1]
            if operator == '/': 
                return numbers[1] / numbers[0]

        operations = "+-*/"
        stack = []
        for token in tokens: 
            
            if token in operations:
                temp = []
                for _ in range(2):
                     temp.append(stack.pop())

                stack.append(float(operation_helper(token, temp)))
                    
            else: 
                stack.append(token)

        return int(stack[0])