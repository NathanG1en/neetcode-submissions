class Solution:
    def isValid(self, s: str) -> bool:
        '''
        1) every open bracket closed by same type
        2) open brackets closed in correct order
        3) every close bracket has corresponding open bracket

        Constraints: length is [1, 1000] -> fine with O(N)/linear space & time 
        Inputs: string Outputs: Boolean Edge: empty list? 

        Plan: 
            want to use a stack to put the open brackets on & 
            when I run into a closed bracket then I check the validity 

            ([{}])
            stack = []
            [{}])
            stack = [(]
            ... 
            }]) 
            stack = [([{]
        '''
        acceptable = {')':'(', ']':'[', '}':'{'}
        stack = []
        for bracket in s: 
            if bracket in acceptable.values(): 
                stack.append(bracket)
            else: 
                if not stack or stack.pop() != acceptable[bracket]: 
                    return False

        return False if stack else True 








