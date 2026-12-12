# 875. Koko Eating Bananas

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        # Step 1: Initial speed always be 1
        speed = 1
        # Step 2: Get maximum piles[i]
        maxPile = max(piles)

        left = 1
        right = maxPile

        while left <= right:
            mid = left + (right - left) // 2
            hours = 0

            # Step 3: hours will be mid value
            for i in range(len(piles)):
                hours += (piles[i] + mid - 1) // mid

            # Step 4: If hours greater than h then move left pointer forward
            if hours > h:
                left = mid + 1
            # Step 5: If hours is less than or equal to h then save the mid value in speed move right pointer inward to fin minimum value than current speed
            elif hours <= h:
                speed = mid
                right = mid - 1

        return speed

sol = Solution()

piles = [3, 6, 7, 11]
h = 8

piles2 = [30, 11, 23, 4, 20]
h2 = 5

piles3 = [805306368,805306368,805306368]
h3 = 1000000000;


print(sol.minEatingSpeed(piles, h)) # Output: 4
print(sol.minEatingSpeed(piles2, h2)) # Output: 30
print(sol.minEatingSpeed(piles3, h3)) # Output: 3
