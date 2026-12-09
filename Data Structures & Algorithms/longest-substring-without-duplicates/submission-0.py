class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        max_len = 0

        for right in range(len(s)):
            while s[right] in seen:       # O(1) lookup
                seen.remove(s[left])      # O(1) removal
                left += 1
            seen.add(s[right])            # O(1) add
            max_len = max(max_len, right - left + 1)

        return max_len
