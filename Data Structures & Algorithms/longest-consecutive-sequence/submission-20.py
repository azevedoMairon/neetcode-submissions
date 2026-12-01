class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)

        longest_consecutive = 0
        
        for i, num in enumerate(nums):
            if num - 1 not in nums_set:
                curr = num
                current_sequence = 1
                while curr + 1 in nums_set:
                    curr += 1
                    current_sequence += 1
                longest_consecutive = max(longest_consecutive, current_sequence)
        
        return longest_consecutive
                