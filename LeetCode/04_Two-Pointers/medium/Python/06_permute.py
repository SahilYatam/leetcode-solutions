# 46. Permutations


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []

        # base case
        if len(nums) == 1:
            return [nums.copy()]

        # Try every number as the number to remove first
        for i in range(len(nums)):
            # Remove the first number from nums and store it in n
            n = nums.pop(0)
            # Recursively generate permutations of the remaining numbers
            perms = self.permute(nums)

            # Add the removed number to the end of every permutation
            for perm in perms:
                perm.append(n)

            # Add all generated permutations to the final result
            result.extend(perms)
            # This prepares nums for the next iteration
            nums.append(n)

        return result


nums = [1, 2, 3]
# Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

# nums = [0,1]
# Output: [[0,1],[1,0]]

sol = Solution()

print(sol.permute(nums))

'''
permute([1, 2, 3])
│
├── Remove 1
│   └── permute([2, 3])
│       ├── Remove 2
│       │   └── permute([3])
│       │       └── [[3]]
│       │
│       │   Append 2 → [[3, 2]]
│       │
│       └── Remove 3
│           └── permute([2])
│               └── [[2]]
│
│           Append 3 → [[2, 3]]
│
│   Append 1 to each result
│   → [[3, 2, 1], [2, 3, 1]]
│
├── Remove 2
│   └── permute([3, 1])
│       └── [[1, 3], [3, 1]]
│
│   Append 2
│   → [[1, 3, 2], [3, 1, 2]]
│
└── Remove 3
    └── permute([1, 2])
        └── [[2, 1], [1, 2]]

    Append 3
    → [[2, 1, 3], [1, 2, 3]]
'''