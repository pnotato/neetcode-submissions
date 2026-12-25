class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            seen[nums[i]] = i

        for i, n in enumerate(nums):
            goal = target - n
            if goal in seen and seen[goal] != i:
                return [i, seen[goal]]
        
        return []