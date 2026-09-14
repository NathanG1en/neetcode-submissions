class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)
        prefix = [0] * n 
        postfix = [0] * n 
        ans = []

        prefix[0] = postfix[-1] = 1 

        # [1, 1, 2, 8]
        # [48, 24, 6, 1]
        for i in range(1, n):
            prefix[i] = nums[i - 1] * prefix[i - 1]

        for i in range(n-2, -1, -1): 
            postfix[i] = nums[i + 1] * postfix[i + 1]
        
        for i in range(n): 
            ans.append(prefix[i] * postfix[i])
    
        return ans