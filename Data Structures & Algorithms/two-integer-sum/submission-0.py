class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums[i] + nums[j] == target, target - nums[i] == nums[j]

        num_and_idx = {}

        # i because we're looking for the index 
        for i in range(len(nums)):

            if target - nums[i] in num_and_idx: 
                i, j = num_and_idx[target - nums[i]], i
                return [i, j]
            
            num_and_idx[nums[i]] = i

