class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        longest = 0
        length = 0
        L, R = 0, 0

        while R < len(s):
            if s[R] in seen:
                L += 1
                while L < R:
                    R -= 1

                seen = set()
                length = 0
            
            seen.add(s[R])
            length += 1
            longest = max(longest, length)
            R += 1
        
        return longest