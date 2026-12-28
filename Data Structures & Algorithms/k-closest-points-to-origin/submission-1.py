class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # max heap solution
        pq = []
        heapq.heapify(pq)

        for x_i, y_i in points:
            dist = -(x_i**2 + y_i**2) # since technically this won't matter if i 1/2 it
            heapq.heappush(pq, [dist, [x_i, y_i]])

            if len(pq) > k:
                heapq.heappop(pq)

        res = []
        while pq:
            dist, x = heapq.heappop(pq)
            res.append(x)

        return res