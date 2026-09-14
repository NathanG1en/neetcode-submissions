class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # target - num_i = num_j

        map_of_nums = {}

        for i in range(len(nums)):
            if (target - nums[i]) in map_of_nums: 
                return [map_of_nums[target - nums[i]] ,i]
            
            map_of_nums[nums[i]] = i

        return []