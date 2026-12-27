class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # technically we can do a binary search and check it, though might not be the best
        l = 1
        r = max(piles) # find the largest number
        res = r

        while(l <= r):
            k = (r + l) // 2
            hours = 0
            for banana in piles:
                hours += math.ceil(banana / k)
            # search the left portion if it fits, and we have a smaller k value
            if hours <= h:
                res = min(res, k)
                r = k - 1
            else:
                l = k + 1

        return res

