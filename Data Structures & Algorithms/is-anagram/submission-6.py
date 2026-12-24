class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        linear O(s + t) to go through each list
        O(s + t) extra space to hold them? 
        '''
        s_counter = Counter(s)
        t_counter = Counter(t)

        return s_counter == t_counter

