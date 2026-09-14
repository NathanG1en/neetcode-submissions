class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_o_nums = set()

        for num in nums: 
            if num in set_o_nums: 
                return True 

            set_o_nums.add(num) 

        
        return False 


