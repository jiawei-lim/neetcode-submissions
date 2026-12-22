class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)

        # len >= 2
        pointer_l = 0
        pointer_r = 1

        longest_substr = 1
        char_set = {s[0]}
        
        while pointer_r < len(s):
            if s[pointer_r] in char_set:
                char_set.remove(s[pointer_l])
                pointer_l += 1
            else:
                char_set.add(s[pointer_r])
                if (pointer_r - pointer_l) + 1 > longest_substr:
                    longest_substr = (pointer_r - pointer_l) + 1
                pointer_r += 1

        return longest_substr
        