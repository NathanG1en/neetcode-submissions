class Solution:
    def isValid(self, s: str) -> bool:
        '''
        1) create a mapping of valid combinations
        2) loop thru symbols, if we are looking at opening brackets, just append to stack
        3) if we find a closing symbol we pop off stack and validate
        4) go thru everything, if stack is empty then we're all gucci, if not, then we're not good
        '''

        acceptable = {')':'(', ']':'[', '}':'{'}
        stack = []

        for symbol in s: 

            if symbol in acceptable.values():
                stack.append(symbol)
            elif not stack or acceptable[symbol] != stack.pop():
                return False
        
        return True if not stack else False