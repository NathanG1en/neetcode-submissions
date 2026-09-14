class Solution:
    def findMin(self, nums: List[int]) -> int:
        global_min = nums[0]
        l, r = 0, len(nums) - 1

        while l <= r: 
            if nums[l] < nums[r]: 
                global_min = min(global_min, nums[l])
            
            m = (l + r) // 2

            global_min = min(global_min, nums[m])
            if nums[m] >= nums[l]: 
                l = m + 1
            else: 
                r = m - 1
        return global_min