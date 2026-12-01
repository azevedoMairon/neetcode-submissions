class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        buckets = [[] for _ in range(3)]

        for num in nums:
            bucket_index = num
            buckets[bucket_index].append(num)

        index = 0
        for bucket in buckets:
            for num in bucket:
                nums[index] = num
                index += 1

        return None

        