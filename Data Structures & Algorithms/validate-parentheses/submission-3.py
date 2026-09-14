class Solution:
    def isValid(self, s: str) -> bool:
        '''
        we want to use a stack here basically add an open one until we get to a closing one, 
        when we pop that off, we need to see the matching opening to the closing one
        '''

        stack = []
        acceptable = {')':'(', ']':'[', '}':'{'}

        for symbol in s: 
            if symbol in acceptable.values(): 
                stack.append(symbol)
            elif not stack or stack.pop() != acceptable[symbol]:
                return False

        return True if len(stack) == 0 else False 