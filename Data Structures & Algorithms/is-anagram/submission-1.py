class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = defaultdict(int)
        t_dict = defaultdict(int)

        if len(s) != len(t): 
            return False 

        for letter in s: 
            s_dict[letter] += 1

        for letter in t: 
            t_dict[letter] += 1

        return s_dict == t_dict 
