# 3. Longest Substring Without Repeating Characters


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hash_set = set()

        left = 0
        max_len = 0

        for right in range(len(s)):
            while s[right] in hash_set:
                hash_set.remove(s[left])
                left += 1

            hash_set.add(s[right])

            current_len = right - left + 1
            max_len = max(max_len, current_len)

        return max_len


sol = Solution()
print(sol.lengthOfLongestSubstring("abcabcbb"))  # 3
print(sol.lengthOfLongestSubstring("bbbbb"))  # 1
print(sol.lengthOfLongestSubstring("pwwkew"))  # 3
print(sol.lengthOfLongestSubstring(""))  # 0
