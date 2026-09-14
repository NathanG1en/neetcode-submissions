class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [0] * n 
        postfix = [0] * n 
        answer = []

        # [1, 2, 4, 6]
        #     _
        # [1, 0, 0, 0]
        #           _
        # [0, 0, 0, 1]


        prefix[0] = postfix[-1] = 1

        for i in range(1, n): 
            prefix[i] = prefix[i - 1] * nums[i - 1]
        for i in range(n-2, -1, -1): 
            postfix[i] = postfix[i + 1] * nums[i + 1]
        for i in range(n): 
            answer.append(prefix[i] * postfix[i])

        return answer
        