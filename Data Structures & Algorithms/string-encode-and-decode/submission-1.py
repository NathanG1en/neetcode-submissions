class Solution:

    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string."""
        return ''.join(f'{len(s)}#{s}' for s in strs)

    def decode(self, s: str) -> List[str]:
        """Decodes a single string back to a list of strings."""
        i = 0
        decoded = []
        while i < len(s):
            # Find the next delimiter ('#')
            j = s.find('#', i)
            length = int(s[i:j])  # Get the length of the string
            i = j + 1  # Move to the start of the string
            decoded.append(s[i:i + length])  # Extract the string
            i += length  # Move to the next encoded segment
        return decoded

