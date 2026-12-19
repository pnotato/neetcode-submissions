class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # dp solution, go from right to left
        # if we encounter a point where (i < j) and t[i] > t[j]
        # we can jump to whatever t[j]'s limit was
        tSize = len(temperatures)
        res = [0] * tSize

        for i in range(tSize - 2, -1, -1):
            j = i + 1
            while j < tSize and temperatures[j] <= temperatures[i]:
                if res[j] == 0: # this means that even the cached result has no larger number, so 0
                    j = tSize # this is done for the loop below to not trigger
                    break
                j += res[j]

            if j < tSize:
                res[i] = j - i

        return res
                



