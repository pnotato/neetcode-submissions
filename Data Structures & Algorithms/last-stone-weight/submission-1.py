class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # python has no max heaps
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while (len(stones) > 1):
            s1 = heapq.heappop(stones)
            s2 = heapq.heappop(stones)

            if s1 == s2:
                continue
            elif s1 < s2:
                heapq.heappush(stones, s1 - s2)
            else:
                heapq.heappush(stones, s2 - s1)

        return -heapq.heappop(stones) if len(stones) == 1 else 0