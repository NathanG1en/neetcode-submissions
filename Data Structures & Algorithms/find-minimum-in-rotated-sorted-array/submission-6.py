class Solution:
    def findMin(self, nums: List[int]) -> int:
        answer = nums[0]

        l, r = 0, len(nums) - 1

        while l <= r: 
            mid = (l + r) // 2
            
            answer = min(answer, nums[mid])

            if nums[mid] <= nums[r]:
                r = mid - 1
            else: 
                l= mid + 1
        return answer

