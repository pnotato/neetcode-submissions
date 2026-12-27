class Solution:
    def binary_search(self, l, r, nums, target):
        if l > r:
            return -1
        midpoint = (l + r) // 2
        if nums[midpoint] > target:
            return self.binary_search(l, midpoint - 1, nums, target)
        elif nums[midpoint] < target:
            return self.binary_search(midpoint + 1, r, nums, target)
        else:
            return midpoint

    def search(self, nums: List[int], target: int) -> int:
        # with recursion
        return self.binary_search(0, len(nums) - 1, nums, target)
    