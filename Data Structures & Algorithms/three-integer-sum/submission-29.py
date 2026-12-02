class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        result = []

        for idx, current in enumerate(sorted_nums):
            target = 0 - current

            if idx > 0 and sorted_nums[idx] == sorted_nums[idx - 1]:
                continue

            L, R = idx + 1, len(sorted_nums) - 1
            while L < R:
                if sorted_nums[L] + sorted_nums[R] == target:
                    result.append([sorted_nums[idx], sorted_nums[L], sorted_nums[R]])
                    L += 1
                    R -= 1
                    while L < R and sorted_nums[L] == sorted_nums[L - 1]:
                        L += 1
                elif sorted_nums[L] + sorted_nums[R] > target:
                    R -= 1
                elif sorted_nums[L] + sorted_nums[R] < target:
                    L += 1
                else: 
                    break
        return result
            

