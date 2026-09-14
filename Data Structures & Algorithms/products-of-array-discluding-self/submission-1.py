class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix * postfix
        n = len(nums)
        prefix = [0] * n 
        postfix = [0] * n 
        answer = []

        prefix[0] = postfix[n - 1] = 1
        # make prefix
        for i in range(1, n): 
            prefix[i] = prefix[i - 1] * nums[i - 1]
        # make postfix
        for i in range(n-2, -1, -1): 
            postfix[i] = postfix[i + 1] * nums[i + 1]
        # combine results 
        for i in range(n): 
            answer.append(prefix[i] * postfix[i])

        return answer 