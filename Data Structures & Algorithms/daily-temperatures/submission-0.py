class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # stack solution
        tempS = len(temperatures)
        res = [0] * tempS
        stack = [] # pair: [temp, index]

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT, stackI = stack.pop() # grab the smaller values index/temp
                res[stackI] = i - stackI # whats the difference between the two indices?
            stack.append([t, i])
        return res
