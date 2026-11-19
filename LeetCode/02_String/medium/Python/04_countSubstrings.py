# 647. Palindromic Substrings


class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        for i in range(len(s)):
            left = i
            right = i

            while left >= 0 and right < len(s) and s[left] == s[right]:
                res += 1
                left -= 1
                right += 1

            left = i
            right = i + 1

            while left >= 0 and right < len(s) and s[left] == s[right]:
                res += 1
                left -= 1
                right += 1

        return res


sol = Solution()
print(sol.countSubstrings("abc"))  # Output: 3
print(sol.countSubstrings("aaa"))  # Output: 6
