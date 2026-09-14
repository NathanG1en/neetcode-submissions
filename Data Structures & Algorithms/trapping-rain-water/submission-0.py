class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        when you find a wall, just search for the next wall. 
        ideally of same or more height. 

        <>-=--<> <>-=-<> <>--=-<>
        '''

        l, r = 0, len(height) - 1
        left_max, right_max, area = 0, 0, 0 

        while l < r: 

            if height[l] < height[r]:
                if height[l] > left_max: 
                    left_max = height[l]
                else: 
                    area += left_max - height[l]
                l += 1
            else: 
                if height[r] > right_max: 
                    right_max = height[r]
                else: 
                    area += right_max - height[r]
                r -= 1

        return area
