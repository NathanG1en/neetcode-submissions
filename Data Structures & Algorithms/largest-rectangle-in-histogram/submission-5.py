class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        

        stack = []
        max_area = 0
        n = len(heights)

        for i, h in enumerate(heights):
            
            while stack and h < stack[-1][0]:
                height, ind = stack.pop() 

                if not stack: 
                    width = i 
                else: 
                    width = i - stack[-1][1] - 1
                
                max_area = max(max_area, height * width )

            stack.append((h, i))
        
        while stack: 
            height, ind = stack.pop()
            if not stack: 
                width = n 
            else: 
                width = n - stack[-1][1] - 1
            
            max_area = max(max_area, height * width)

        return max_area