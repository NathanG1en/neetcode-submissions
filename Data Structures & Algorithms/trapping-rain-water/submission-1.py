class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        inputs: height - elevantion map 

        output(s): max area of water than can be trapped in between bars

        pattern: two ptrs

        plan: 
            relation i want to keep track of
            (min(l, r) - h[i])_+ => max(0, min(l, r) -h[i]) @ each point

            so we start both left & right at beginning
            then, we go til we hit height > 0, then we keep 
            going until we get another wall, then calculate that relation
        '''

        n = len(height)
        max_left = [0] * n 
        max_right = [0] * n
        curr_left = 0
        curr_right = 0
        for i in range(len(height)):
            max_left[i] = curr_left
            curr_left = max(height[i], curr_left)
            

        for i in range(len(height)-1, -1, -1):
            max_right[i] = (curr_right)
            curr_right = max(height[i], curr_right)

        ans = []
        for i in range(len(height)): 
            ans.append(max(min(max_left[i], max_right[i]) - height[i], 0))
        
        return sum(ans)




