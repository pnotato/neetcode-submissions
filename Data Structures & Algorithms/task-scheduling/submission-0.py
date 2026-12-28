class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # we can add from a max heap to find the most frequent value, 
        # getting rid of it first.
        # we also need a queue to keep track of what has already been added.

        count = Counter(tasks) # count occurances of each character to a hashmap
        maxHeap = [-c for c in count.values()]
        heapq.heapify(maxHeap)

        time = 0
        q = deque() # pairs of [-cnt, idletime]
        while maxHeap or q:
            time += 1
            if maxHeap:
                cnt = 1 + heapq.heappop(maxHeap) # since we're negative for max
                if cnt:
                    q.append([cnt, time+n])

            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        return time

