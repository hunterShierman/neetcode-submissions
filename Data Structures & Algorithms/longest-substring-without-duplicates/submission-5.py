class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxSub = 0

        left = 0
        right = 0
        seen = {}

        while right < len(s):
            curr = s[right]
            seen[curr] = seen.get(curr, 0) + 1

            # repeated substring remove all elements until substring clean
            if seen[curr] > 1:
                while seen[curr] > 1:
                    seen[s[left]] -= 1
                    left += 1

            # check the legnth of substring 
            length = right - left + 1
            maxSub = max(maxSub, length)
            right += 1

        return maxSub


        