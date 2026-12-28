class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pq = []
        heapq.heapify(pq)
        
        # keep a dict of {distance, index}
        distances = {}
        for x_i, y_i in points:
            dist = (x_i**2 + y_i**2)**(1/2)
            heapq.heappush(pq, [dist, [x_i, y_i]])

        res = []
        for i in range(k):
            val, points = heapq.heappop(pq)
            res.append(points)

        return res