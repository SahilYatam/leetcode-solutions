# 76. Minimum Window Substring

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        # Count how many times each character is required
        required = {}
        for char in t:
            required[char] = required.get(char, 0) + 1

        # Count characters in the current window
        window = {}

        formed = 0
        required_unique = len(required)

        left = 0
        best_start = 0
        best_len = len(s) + 1

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1

            # A character's requirement is now full satisfied
            if char in required and window[char] == required[char]:
                formed += 1

            # while the window contains everyting we need,
            # try to make it smaller
            while formed == required_unique:
                current_len = right - left + 1

                if current_len < best_len:
                    best_start = left
                    best_len = current_len

                # Remove the leftmost character from the window
                left_char = s[left]
                window[left_char] -= 1

                # did removing it make the window invalid?
                if(
                    left_char in required 
                    and window[left_char] < required[left_char]
                ): 
                    formed -= 1

                left += 1

        if best_len > len(s):
            return ""

        return s[best_start:best_start + best_len]

sol = Solution()

print(sol.minWindow("ADOBECODEBANC", "ABC")) # Output: "BANC"
print(sol.minWindow("a", "a")) # Output: "a"
print(sol.minWindow("a", "aa")) # Output: ""

