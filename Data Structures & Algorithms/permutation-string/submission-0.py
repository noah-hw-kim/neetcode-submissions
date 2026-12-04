"""
Example 1:
Input: s1 = "abc", s2 = "lecabee"
Output: true

abc -> cab with reordering

Example 2:
Input: s1 = "abc", s2 = "lecaabee"
Output: false

abc -> caab? we have another "a" left

Constraints:
1 <= s1.length, s2.length <= 10000

Approach
Example 1:
Input: s1 = "abc", s2 = "lecabee"
Output: true

Brute Force (counter)
{
a:1
b:1
c:1
}

start with l -> x
{
l:1
}

le -> x
{
l:1
e:1
}

...

start with e -> x
start with c
{
c:1
a:1
b:1
}
-> we found a same combination(counter) -> return true


Example 2:
Input: s1 = "abc", s2 = "lecaabee"
Output: false
start with c and caa
{
c:1
a:2
}

aa (remove c)
{
a:2
}

a (remove a)
{
a:1
}

ab
{
a:1
b:1
}

abe
{
a:1
b:1
e:1
}
-> reduce window

-> decrement window by moving first pointer until we meet the counter condition which is current counter has chars in s1 counter and the counter number is less or equal to s1 counter for the current char

"""

from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_counter = defaultdict(int)
        s2_counter = defaultdict(int)

        for i in range(len(s1)):
            s1_counter[s1[i]] += 1
            s2_counter[s2[i]] += 1
        
        if s1_counter == s2_counter:
            return True

        l = 0

        for r in range(len(s1), len(s2)):
            cur_char = s2[r]
            s2_counter[cur_char] += 1

            while (r - l + 1 > len(s1)):
                window_first_char = s2[l]
                s2_counter[window_first_char] -= 1
                if s2_counter[window_first_char] == 0:
                    s2_counter.pop(window_first_char)
                    # del s2_counter[window_first_char]
                
                l += 1

            if s1_counter == s2_counter:
                return True

            print(r)
            print(s2_counter)

        return False






        