class Solution:
    def isValid(self, s: str) -> bool:
        '''
        plan: 
            create a dictionary w/ acceptable combinations
            use a stack to keep track of most recent character we're dealing w/

            go thru each character 
            start adding characters to stack
            then, when we get to things that are not (, [, or { we start validating. 

            if we still have anything left in our stack, then its invalid, if not, then we're all good

        '''

        combinations = {')':'(', ']':'[', '}':'{'}
        stack = []

        for symbol in s: 
            if symbol in combinations.values(): 
                stack.append(symbol)
            
            elif not stack or combinations[symbol] != stack.pop():
                return False
            
            print(stack)

        return False if stack else True