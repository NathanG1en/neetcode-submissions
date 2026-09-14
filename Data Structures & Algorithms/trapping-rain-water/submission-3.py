class Solution:
    def trap(self, height: List[int]) -> int:
        
        max_left, max_right = height[0], height[-1]
        l, r = 0, len(height) - 1
        answer = 0 

        while l < r: 
            
            if height[l] < height[r]: 
                l += 1
                answer += max(max_left - height[l], 0)
                max_left = max(max_left, height[l])

            else: 
                r -= 1
                answer += max(max_right - height[r], 0)
                max_right = max(max_right, height[r])

        return answer
