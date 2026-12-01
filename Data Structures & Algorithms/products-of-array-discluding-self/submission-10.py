class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        cumulative_result = 1
        zero_count = nums.count(0)
        output = []

        if zero_count > 1:
            return [0] * len(nums)

        for num in nums:
            if num != 0:
                cumulative_result = cumulative_result * num
        
        for num in nums:
            if zero_count == 1:
                output.append(cumulative_result if num == 0 else 0)
            else:
                output.append(cumulative_result // num)
        
        return output