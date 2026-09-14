class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_map = {}

        for i in range(len(nums)): 
            goal = target - nums[i]
            if goal in nums_map.keys(): 
                return [nums_map[goal], i]
            
            nums_map[nums[i]] = i

        return [-1, -1]