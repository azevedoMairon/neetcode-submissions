class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicatesHash = {}

        for num in nums:
            if num in duplicatesHash:
                return True
            
            duplicatesHash[num] = True
        
        return False