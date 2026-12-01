class Solution:
    def helper(self, i, combs, curr_comb, nums):
        if i >= len(nums):
            combs.append(curr_comb.copy())
            return

        curr_comb.append(nums[i])
        self.helper(i + 1, combs, curr_comb, nums)
        curr_comb.pop()

        while i + 1 < len(nums) and nums[i] == nums[i + 1]:
            i += 1

        self.helper(i + 1, combs, curr_comb, nums)


    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        combs = []
        curr_comb = []

        self.helper(0, combs, curr_comb, nums)

        return combs
        