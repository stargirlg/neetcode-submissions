
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        freq = {}
        left = 0
        max_length = 0

        for right in range(len(s)):

            char = s[right]
            freq[char] = freq.get(char, 0) + 1

            while (right - left + 1) - max(freq.values()) > k:

                left_char = s[left]
                freq[left_char] -= 1

                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length
