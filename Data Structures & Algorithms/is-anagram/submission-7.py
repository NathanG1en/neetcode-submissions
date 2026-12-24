class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        linear O(s + t) to go through each list
        O(1) extra space to hold them? 
        '''

        if len(s) != len(t): 
            return False

        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1

        return not any(count)
