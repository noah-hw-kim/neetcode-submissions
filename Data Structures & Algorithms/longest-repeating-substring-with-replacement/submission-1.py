"""
Input: s = "XYYX", k = 2
Output: 4

XXXX
YYYY
=> 4

Input: s = "AAABABB", k = 1
Output: 5

AAAAABB
AAABBBB
=> 5

Constraints:
1 <= s.length <= 10^4
0 <= k <= s.length
s consists of only uppercase english characters.

Approach:
Input: s = "AAABABB", k = 1
Output: 5

A
AA
AAA
AAAB -> still okay. we can replace B to A
AAABA
AAABAB -> not okay. We can't replcace two B to A -> what do we need to do

AABAB -> still problem. Minority B has 2 chars
ABAB -> still problem. Minority B has 2 chars
BAB -> solved. Miniority A has 1 char

BABB -> still good.

1) what's the majority characters. We're replacing minor characters -> hashmap?
2) how many different characters there are except the majority characters

A:4
B:2

minority_ct = window_len - majority_ct

if minority_ct >= k
=> shrink window

How do we shirnk window?
1) decrement left pointer count
2) move left pointer
3) calculate window validity. minority_ct >= k
4) is our window valid? if not recalculate again

=> time complexity? less than O(n^2) but can't tell, space: O(n)

"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        l = 0
        char_counter = {}
        max_freq = 0

        for r in range(len(s)):
            if s[r] not in char_counter:
                char_counter[s[r]] = 0
            char_counter[s[r]] += 1
            max_freq = max(max_freq, char_counter[s[r]])

            while (r - l + 1) - max(char_counter.values()) > k:
                char_counter[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)
        
        return res

        
            

        