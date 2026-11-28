class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dupli = set()
        left = 0
        right = 0
        count = 0
        maxC = 0
        while right < len(s):
            if s[right] in dupli:
                dupli.remove(s[left])
                count -= 1
                left += 1
            else:
                dupli.add(s[right])
                count += 1
                right += 1
            if count > maxC:
                maxC = count
        return maxC