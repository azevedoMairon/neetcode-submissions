class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        sequences = {}
        longest = 0

        for num in nums:
            previousNum = num - 1

            if previousNum not in nums:
                sequences[num] = 1
                if longest < 1:
                    longest = 1
            else:
                continue

            while num + sequences[num] in nums:
                sequences[num] += 1
                if sequences[num] > longest:
                    longest = sequences[num]

        return longest



