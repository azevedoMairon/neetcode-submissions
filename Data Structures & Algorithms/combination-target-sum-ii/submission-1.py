class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        def backtracking(combs, curr_comb, curr_sum, start, candidates, target):
            if curr_sum == target:
                combs.append(curr_comb.copy())
                return
            # i = 3
            # curr_sum = 7
            #     .   
            # 1 , 2 , 2 , 4 , 5 , 6 , 9
            # [1, ]
            # [[1, 2, 5], ]

            for i in range(start, len(candidates)):
                accumulated_sum = curr_sum + candidates[i]
                
                if accumulated_sum > target:
                    break

                if i > start and candidates[i] == candidates[i-1]:
                    continue
                
                next_idx = i + 1
                curr_comb.append(candidates[i])
                backtracking(combs, curr_comb, accumulated_sum, next_idx, candidates, target)
                curr_comb.pop()



        combs, curr_comb, curr_sum, start = [], [], 0, 0
        candidates.sort()

        backtracking(combs, curr_comb, curr_sum, start, candidates, target)
        return combs


        



# def helper(self, start, curr_comb, curr_sum, combinations, nums, target):
#     if curr_sum == target:
#         combinations.append(curr_comb.copy())
#         return
    
#     for i in range(start, len(nums)):
#         if curr_sum + nums[i] > target:
#             break
        
#         curr_comb.append(nums[i])
#         self.helper(i, curr_comb, curr_sum + nums[i], combinations, nums, target)
#         curr_comb.pop()


# def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
#     nums.sort()
#     combinations = []
#     self.helper(0, [], 0, combinations, nums, target)
#     return combinations 