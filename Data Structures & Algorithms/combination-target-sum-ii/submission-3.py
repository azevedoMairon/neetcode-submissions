class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        def backtracking(combs, curr_comb, curr_sum, start, candidates, target):
            if curr_sum == target:
                combs.append(curr_comb.copy())
                return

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