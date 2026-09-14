class Solution:

    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string."""
        # mylist = [f"{len(s)}#{s}" for s in strs]
        # print(mylist)
        return ''.join(f"{len(s)}#{s}" for s in strs)


    def decode(self, s: str) -> List[str]:
        """Decodes a single string back to a list of strings."""
        i = 0 
        decoded = []
        while i < len(s): 
            # search thru string to find #, start at idx i
            j = s.find('#', i)
            # get length of string [i:j] is just the num 
            length = int(s[i:j])
            # move i to the actual first letter
            i = j + 1
            # append answer to list 
            decoded.append(s[i: i + length])
            # move on to the next word 
            i += length 

        return decoded








        # i = 0 
        # decoded = []
        # # while i is less than the len of encoded string 
        # while i < len(s): 
        #     j = s.find('#', i)
        #     length = int(s[i:j])

        #     i = j + 1 # moves that jawn right in front of the hashtag fr

        #     decoded.append(s[i: (i + length)])
        #     i += length

        # return decoded 


        

