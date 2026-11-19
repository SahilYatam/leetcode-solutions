# 179. Largest Number

from functools import cmp_to_key

class Solution:
    def compare(self, a: str, b: str) -> int:

        if a + b > b + a: 
            return -1 # Place 'a' before 'b'
        elif a + b < b + a:
            return 1 # Place 'b' before 'a'
        else:
            return 0
        

    def largestNumber(self, nums: list[int]) -> str:
        arrNums = []

        # Convert int to str
        for num in nums:
            arrNums.append(str(num))

        # Sort using custom greedy function
        sortedArrNums = sorted(arrNums, key=cmp_to_key(self.compare))

        # Edge case
        if sortedArrNums[0] == "0":
            return "0"
        
        return "".join(sortedArrNums)
        

        


sol = Solution()

print(sol.largestNumber([10, 2])) # Output: "210"
print(sol.largestNumber([3, 30, 34, 5, 9])) # Output: "9534330"
print(sol.largestNumber([0, 0, 0])) # Output: "0"
print(sol.largestNumber([0, 10, 2])) # Output: "2100"

