class Solution:
    def helper(self, idx, curr_comb, combinations, nums, target):
        if sum(curr_comb) == target:
            combinations.append(curr_comb.copy())
            return
        if sum(curr_comb) > target or idx > (len(nums) - 1):
            return
        
        curr_number = nums[idx]
        curr_comb.append(curr_number)
        self.helper(idx, curr_comb, combinations, nums, target)

        curr_comb.pop()
        self.helper(idx + 1, curr_comb, combinations, nums, target)


    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        start_index = 0
        current_comb = []
        combinations = []

        self.helper(start_index, current_comb, combinations, nums, target)

        return combinations        