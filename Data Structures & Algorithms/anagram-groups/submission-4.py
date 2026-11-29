class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        seen_dict = defaultdict(list)

        for string in strs: 

            current_hash = [0] * 26 

            for letter in string: 
                current_hash[ord(letter) - ord('a')] += 1

            seen_dict[tuple(current_hash)].append(string)

        return list(seen_dict.values())