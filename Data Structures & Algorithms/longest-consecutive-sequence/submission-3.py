class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # get counter of occurrences, put on heap, pop off until we get something not <= 1, don't count == 
        set_o_nums = set(nums)
        longest = 0 

        for num in set_o_nums: 
            if (num - 1) not in set_o_nums: 
                length = 1
                while (num + length) in set_o_nums: 
                    length += 1
                longest = max(length, longest)
        return longest 
