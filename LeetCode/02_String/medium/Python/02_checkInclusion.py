# 567. Permutation in String


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # If s1 is longer than s2, s2 cannot contain a permutation of s1.
        if len(s1) > len(s2):
            return False

        # Each array stores the frequency of letters a-z.
        # Index 0 represents 'a', index 1 represents 'b', and so on.
        s1Count = [0] * 26
        s2Count = [0] * 26

        # Build frequency counts for s1 and the first window of s2.
        # The window has the same length as s1.
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord("a")] += 1
            s2Count[ord(s2[i]) - ord("a")] += 1

        # Count how many of the 26 letter frequencies currently match.
        # If all 26 match, the window is a permutation of s1.
        matches = 0
        for i in range(26):
            if s1Count[i] == s2Count[i]:
                matches += 1

        # Sliding window boundaries.
        # l = left boundary; r = right boundary.
        l = 0

        # Move the window one character to the right each iteration.
        # The initial window covers s2[0 : len(s1)].
        for r in range(len(s1), len(s2)):

            # Check whether the current window matches s1
            # before moving it to the next position.
            if matches == 26:
                return True

            # STEP 1: Add the new rightmost character to the window.
            index = ord(s2[r]) - ord("a")
            s2Count[index] += 1

            # Update the match count only if this character's frequency
            # changes from matching to not matching, or vice versa.
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] + 1 == s2Count[index]:
                matches -= 1

            # STEP 2: Remove the old leftmost character from the window.
            index = ord(s2[l]) - ord("a")
            s2Count[index] -= 1

            # Update the match count after removing the character.
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] - 1 == s2Count[index]:
                matches -= 1

            # Move the left boundary forward to maintain the window size.
            l += 1

        # The final window has not been checked inside the loop,
        # so check it here.
        return matches == 26


# s1 = "ab"
# s2 = "eidbaooo"
# Output: true

s1 = "ab"
s2 = "eidboaoo"
# Output: false

sol = Solution()
print(sol.checkInclusion(s1, s2))
