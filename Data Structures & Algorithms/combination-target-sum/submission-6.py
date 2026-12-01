class Solution:
    def helper(self, start, curr_comb, curr_sum, combinations, nums, target):
        if curr_sum == target:
            combinations.append(curr_comb.copy())
            return
        
        for i in range(start, len(nums)):
            if curr_sum + nums[i] > target:
                break
            
            curr_comb.append(nums[i])
            self.helper(i, curr_comb, curr_sum + nums[i], combinations, nums, target)
            curr_comb.pop()


    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        combinations = []
        self.helper(0, [], 0, combinations, nums, target)
        return combinations        