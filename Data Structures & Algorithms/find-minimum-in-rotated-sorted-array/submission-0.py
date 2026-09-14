class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        curr_min = float('inf')

        while l <= r:
            mid = (l + r) // 2
            curr_min = min(curr_min, nums[mid])

            # If right half is sorted:
            if nums[mid] <= nums[r]:
                r = mid - 1
            else:
                l = mid + 1
        
        return curr_min