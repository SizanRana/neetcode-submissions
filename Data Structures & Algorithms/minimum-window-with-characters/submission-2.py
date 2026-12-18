class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): return ""

        have_dictionary, need_dictionary = defaultdict(int), defaultdict(int)

        for i in range(len(t)):
            have_dictionary[t[i]] = 0
            need_dictionary[t[i]] += 1
        
        need, have = len(need_dictionary), 0

        l = 0
        result = [-1, -1]

        def update_result(start, end):
            if result[0] == -1:
                result[0] = start
                result[1] = end
            elif (end -1) - start < (result[1] - 1) - result[0]:
                result[0] = start
                result[1] = end

        for i in range(len(s)):
            
            if s[i] in need_dictionary:
                have_dictionary[s[i]] += 1
                have += 1 if have_dictionary[s[i]] == need_dictionary[s[i]] else 0
        
            while need == have:
                update_result(l, i)
                if s[l] in have_dictionary:
                    have_dictionary[s[l]] -= 1
                    have -= 0 if have_dictionary[s[l]] >=  need_dictionary[s[l]] else 1
                l += 1

        return "" if result[0] == -1 else s[result[0] : result[1] + 1]

        



        