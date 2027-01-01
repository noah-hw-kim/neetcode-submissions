"""
- All the timestamps of set are strictly increasing.

===========
Approach

Brute Force (stack)

{
"alice":[["happy",1],["sad",3]]
}

- search from the back and return
- very slow. what if the list is growing while we search timestamp 1. O(n)

Better approach
- Think if stack is appropriate
- set takes O(1) * requests
- get takes O(n) * requests
- e.g. we have 10^3 in a single list. we want to get the first element. we need to go O(n). => can we do binary search or two ways search?

- binary search
m = 500 => check if timestamp is over or less
m = 250 => check if timestamp is over or less
m = ...

update most closest index answer to timestamp



"""


class TimeMap:

    def __init__(self):
        self.time_based_dict = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_based_dict:
            self.time_based_dict[key] = []

        self.time_based_dict[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.time_based_dict:
            return ""
        
        values = self.time_based_dict[key]
        l, r = 0, len(values) - 1
        closest_ans_idx = -1

        while l <= r:
            m = l + (r - l) // 2
            val, time = values[m][0], values[m][1]

            if time > timestamp:
                r = m - 1
            elif time < timestamp:
                closest_ans_idx = max(closest_ans_idx, m)
                l = m + 1
            else:
                return val

        return values[closest_ans_idx][0] if closest_ans_idx != -1 else ""

        # values = self.time_based_dict[key]

        # for i in range(len(values) - 1, -1, -1):
        #     val, time = values[i][0], values[i][1]

        #     if time <= timestamp:
        #         return val
        # return ""

        
