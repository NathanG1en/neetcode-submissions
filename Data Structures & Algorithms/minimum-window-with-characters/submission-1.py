class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if t == "": 
            return ""

        count_t, window = defaultdict(int), defaultdict(int)

        for c in t: 
            count_t[c] += 1

        have = 0 
        need = len(count_t)
        print(f"we need {need}")

        best_indices = [-1, -1]
        best_length = float('inf')

        l = 0 
        for r in range(len(s)):
            right_char = s[r]
            window[right_char] += 1

            if right_char in count_t and count_t[right_char] == window[right_char]:
                have += 1 

            while have == need: 
                print(f"character: {s[l]} and index {l}")
                left_char = s[l]
                window_length = (r - l) + 1

                if window_length < best_length: 
                    best_length = window_length
                    best_result = [l, r]

                window[left_char] -= 1
                
                if left_char in count_t and window[left_char] < count_t[left_char]: 
                    have -= 1 

                l += 1

        return s[best_result[0]:best_result[1] + 1] if best_length != float('inf') else ""