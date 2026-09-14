class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        ans = defaultdict(list) # mapping character count to list of anagrams

        for s in strs: 
            count = [0] * 26 # one for each character
            for c in s: # every character in each string 
                count[ord(c) - ord('a')] += 1 # ascii value of character - 'a' (a is index 0) 
            ans[tuple(count)].append(s)
        return list(ans.values())