
from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(t) > len(s):
            return ""

        need = Counter(t)
        window = {}

        have = 0
        required = len(need)

        left = 0
        min_len = float("inf")
        start = 0

        for right in range(len(s)):

            c = s[right]
            window[c] = window.get(c, 0) + 1

            if c in need and window[c] == need[c]:
                have += 1

            while have == required:

                length = right - left + 1

                if length < min_len:
                    min_len = length
                    start = left

                left_char = s[left]
                window[left_char] -= 1

                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1

                left += 1

        if min_len == float("inf"):
            return ""

        return s[start:start + min_len]
