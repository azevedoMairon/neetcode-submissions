class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_freq = Counter(s1)
        window_freq = Counter(s2[:len(s1)])
        
        if s1_freq == window_freq:
            return True

        left = 0
        for right in range(len(s1), len(s2)):
            window_freq[s2[right]] += 1

            left_char = s2[left]
            window_freq[left_char] -= 1
            if window_freq[left_char] == 0:
                del window_freq[left_char]

            left += 1

            if s1_freq == window_freq:
                return True

        return False